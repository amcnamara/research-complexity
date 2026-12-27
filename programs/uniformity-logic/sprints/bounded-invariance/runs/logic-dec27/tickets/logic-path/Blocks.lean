/- Two-round tests for constancy and the zero-answer transcript obstruction.
   Checked under the repository's lean/lean-toolchain. -/
import Std

namespace PathBlocks

def prev (m i : Nat) : Nat := if i = 0 then m - 1 else i - 1

def nextIndex (m i : Nat) : Nat := if i + 1 < m then i + 1 else 0

private theorem prev_lt {m i : Nat} (hi : i < m) : prev m i < m := by
  unfold prev
  split <;> omega

private theorem prev_next {m i : Nat} (hi : i < m) : prev m (nextIndex m i) = i := by
  unfold nextIndex
  split <;> unfold prev <;> split <;> omega

private theorem same_on_cycle (m : Nat) (a : Nat → Bool)
    (step : ∀ i, i < m → a i = false → a (nextIndex m i) = false) :
    ∀ i, i < m → a i = a 0 := by
  have to_zero : ∀ d i, i < m → m - i = d → a i = false → a 0 = false := by
    intro d
    induction d with
    | zero => intro i hi hd; omega
    | succ d ih =>
      intro i hi hd h
      have h' := step i hi h
      unfold nextIndex at h'
      split at h'
      · exact ih (i+1) (by omega) (by omega) h'
      · exact h'
  have from_zero (h : a 0 = false) : ∀ i, i < m → a i = false := by
    intro i
    induction i with
    | zero => exact fun _ => h
    | succ i ih =>
      intro hi
      have e := step i (by omega) (ih (by omega))
      simpa [nextIndex, hi] using e
  intro i hi
  cases h : a i with
  | false => exact (to_zero _ i hi rfl h).symm
  | true =>
    cases e : a 0 with
    | true => rfl
    | false => exact absurd (from_zero e i hi) (by simp [h])

/-- The first query a i selects which of the two neighbouring rows to read.
    Each row has r+1 entries, giving r+2 queries in total. -/
def readRow {r : Nat} (m : Nat) (a : Nat → Bool) (x : Nat → Fin (r+1) → Bool)
    (i : Nat) (j : Fin (r+1)) : Bool :=
  if a i then x (prev m i) j else x i j

/-- No comparison detects disagreement iff all covered entries have the same bit.
    The entries may repeat, so a short final row can be padded by copies. -/
theorem cyclic_agreement {r : Nat} (m : Nat) (a : Nat → Bool)
    (x : Nat → Fin (r+1) → Bool) :
    (∀ i, i < m → ∀ j, readRow m a x i j = a i) ↔
    ∃ b : Bool, ∀ i, i < m → a i = b ∧ ∀ j, x i j = b := by
  constructor
  · intro ok
    have step : ∀ i, i < m → a i = false → a (nextIndex m i) = false := by
      intro i hi h
      have hn : nextIndex m i < m := by unfold nextIndex; split <;> omega
      cases e : a (nextIndex m i) with
      | false => rfl
      | true =>
        have hf := ok i hi 0
        have ht := ok (nextIndex m i) hn 0
        simp [readRow, h] at hf
        simp [readRow, e, prev_next hi, hf] at ht
    have eq := same_on_cycle m a step
    refine ⟨a 0, fun i hi => ⟨eq i hi, fun j => ?_⟩⟩
    cases h : a 0 with
    | false => simpa [readRow, eq i hi, h] using ok i hi j
    | true =>
      have hn : nextIndex m i < m := by unfold nextIndex; split <;> omega
      simpa [readRow, eq _ hn, h, prev_next hi] using ok (nextIndex m i) hn j
  · rintro ⟨b, same⟩ i hi j
    simp [readRow, (same i hi).1, (same i hi).2 j, (same _ (prev_lt hi)).2 j]

/-- A deterministic adaptive test. The second subtree receives a true answer. -/
inductive Test (X : Type) where
  | stop (b : Bool)
  | ask (x : X) (no yes : Test X)

namespace Test
variable {X : Type}

def run (f : X → Bool) : Test X → Bool
  | .stop b => b
  | .ask x no yes => if f x then run f yes else run f no

def depth : Test X → Nat
  | .stop _ => 0
  | .ask _ no yes => 1 + max no.depth yes.depth

def zeros : Test X → List X
  | .stop _ => []
  | .ask x no _ => x :: no.zeros

theorem zero_length (t : Test X) : t.zeros.length ≤ t.depth := by
  induction t with
  | stop => exact Nat.le_refl 0
  | ask x no yes ih _ =>
    simp only [zeros, List.length_cons, depth]
    omega

theorem miss (t : Test X) (f : X → Bool) (h : ∀ x ∈ t.zeros, f x = false) :
    t.run f = t.run (fun _ => false) := by
  induction t with
  | stop => rfl
  | ask x no yes ih _ =>
    have hx := h x (by simp [zeros])
    have hno := ih (fun y hy => h y (by simp [zeros, hy]))
    simp [run, hx, hno]

theorem point_coverage [DecidableEq X] (tests : List (Test X)) (x : X)
    (detected : ∃ t ∈ tests, t.run (fun y => decide (y = x)) ≠ t.run (fun _ => false)) :
    x ∈ tests.flatMap zeros := by
  obtain ⟨t, ht, hd⟩ := detected
  apply List.mem_flatMap.mpr
  refine ⟨t, ht, ?_⟩
  by_cases hn : x ∈ t.zeros
  · exact hn
  exfalso
  apply hd
  apply miss
  intro y hy
  have hne : y ≠ x := fun h => hn (h ▸ hy)
  simp [hne]

theorem query_budget (tests : List (Test X)) (q : Nat)
    (cap : ∀ t ∈ tests, t.depth ≤ q) :
    (tests.flatMap zeros).length ≤ tests.length * q := by
  induction tests with
  | nil => simp
  | cons t ts ih =>
    have h := Nat.le_trans (zero_length t) (cap t (by simp))
    have rest := ih (fun t ht => cap t (by simp [ht]))
    simp only [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul]
    omega

private theorem count_hits [DecidableEq X] (xs ys : List X) (nd : xs.Nodup)
    (sub : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx := sub x (by simp)
    obtain ⟨hn, nd'⟩ := List.nodup_cons.mp nd
    have rest : xs.length ≤ (ys.erase x).length := by
      apply ih _ nd'
      intro y hy
      have hne : y ≠ x := fun e => hn (e ▸ hy)
      exact (List.mem_erase_of_ne hne).mpr (sub y (by simp [hy]))
    rw [List.length_erase_of_mem hx] at rest
    cases ys with
    | nil => simp at hx
    | cons _ _ => simp at rest ⊢; omega

/-- If every point flip in a list of distinct inputs changes some answer,
    the total worst-case query budget covers that list. -/
theorem adaptive_lower [DecidableEq X] (tests : List (Test X)) (q : Nat)
    (cap : ∀ t ∈ tests, t.depth ≤ q) (xs : List X) (nd : xs.Nodup)
    (hit : ∀ x ∈ xs, ∃ t ∈ tests,
      t.run (fun y => decide (y = x)) ≠ t.run (fun _ => false)) :
    xs.length ≤ tests.length * q :=
  Nat.le_trans (count_hits xs _ nd (fun x hx => point_coverage tests x (hit x hx)))
    (query_budget tests q cap)

end Test

#print axioms cyclic_agreement
#print axioms Test.point_coverage
#print axioms Test.query_budget
#print axioms Test.adaptive_lower
end PathBlocks
