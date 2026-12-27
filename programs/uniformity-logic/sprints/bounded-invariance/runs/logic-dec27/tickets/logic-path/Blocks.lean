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

/- Lower bound when both orientations can be evaluated. A function of degree at
   most d here is a mod-two sum of functions on at most d coordinates each. -/
namespace PathBlocks.Exchange

variable {X : Type}
abbrev Fn (X : Type) := (X → Bool) → Bool

inductive Degree : Nat → Fn X → Prop where
  | localBit {n : Nat} {p : Fn X} (s : List X) (hs : s.length ≤ n)
      (dep : ∀ a b : X → Bool, (∀ x ∈ s, a x = b x) → p a = p b) : Degree n p
  | add {n : Nat} {p r : Fn X} (hp : Degree n p) (hr : Degree n r) :
      Degree n (fun a => p a ^^ r a)

variable {n k : Nat} {p r : Fn X}

theorem Degree.raise (hp : Degree n p) (le : n ≤ k) : Degree k p := by
  induction hp with
  | localBit s hs dep => exact .localBit s (Nat.le_trans hs le) dep
  | add _ _ ih jh => exact .add ih jh

theorem Degree.mul (hp : Degree n p) (hr : Degree k r) :
    Degree (n+k) (fun a => p a && r a) := by
  induction hp with
  | @localBit p s hs dep =>
    induction hr with
    | localBit t ht dep' =>
      refine .localBit (s ++ t) (by rw [List.length_append]; omega) ?_
      intro a b e
      have e₁ := dep a b (fun x hx => e x (List.mem_append_left _ hx))
      have e₂ := dep' a b (fun x hx => e x (List.mem_append_right _ hx))
      simp only [e₁, e₂]
    | @add g h _ _ ih jh =>
      have e : (fun a => p a && (g a ^^ h a)) =
          (fun a => (p a && g a) ^^ (p a && h a)) := by
        funext a
        cases p a <;> simp
      rw [e]
      exact .add ih jh
  | @add f g _ _ ih jh =>
    have e : (fun a => (f a ^^ g a) && r a) =
        (fun a => (f a && r a) ^^ (g a && r a)) := by
      funext a
      cases r a <;> simp
    rw [e]
    exact .add ih jh

theorem constant (b : Bool) : Degree n (fun _ : X → Bool => b) :=
  .localBit [] (by simp) (by intro _ _ _; rfl)

theorem depth_degree (t : Test X) : Degree t.depth (fun a => t.run a) := by
  induction t with
  | stop b => exact constant b
  | ask x l h il ih =>
    have on : Degree 1 (fun a : X → Bool => a x) :=
      .localBit [x] (by simp) (fun a b e => e x (by simp))
    have off : Degree 1 (fun a : X → Bool => !(a x)) :=
      .localBit [x] (by simp) (fun a b e => congrArg Bool.not (e x (by simp)))
    have e : (fun a => (Test.ask x l h).run a) =
        (fun a => (!(a x) && l.run a) ^^ (a x && h.run a)) := by
      funext a
      cases ha : a x <;> simp [Test.run, ha]
    rw [e, Test.depth]
    exact .add ((off.mul il).raise (by omega)) ((on.mul ih).raise (by omega))

def agree (ts : List (Test X × Test X)) (a : X → Bool) : Bool :=
  ts.all (fun t => t.1.run a == t.2.run a)

theorem degree_agree (ts : List (Test X × Test X)) (q : Nat)
    (cap : ∀ t ∈ ts, t.1.depth ≤ q ∧ t.2.depth ≤ q) :
    Degree (ts.length*q) (agree ts) := by
  induction ts with
  | nil => exact constant true
  | cons t ts ih =>
    obtain ⟨hl, hr⟩ := cap t (by simp)
    have eq : (fun a => (t.1.run a == t.2.run a)) =
        (fun a => true ^^ (t.1.run a ^^ t.2.run a)) := by
      funext a
      cases t.1.run a <;> cases t.2.run a <;> rfl
    have front : Degree q (fun a => t.1.run a == t.2.run a) := by
      rw [eq]
      exact .add (constant true) (.add ((depth_degree _).raise hl) ((depth_degree _).raise hr))
    have rest := ih (fun y hy => cap y (by simp [hy]))
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
    exact front.mul rest

variable [DecidableEq X]

def setBit (a : X → Bool) (x : X) (b : Bool) : X → Bool :=
  fun y => if y = x then b else a y

/-- XOR on the subcube spanned by xs. -/
def parity (p : Fn X) : List X → (X → Bool) → Bool
  | [], a => p a
  | x :: xs, a => parity p xs (setBit a x false) ^^ parity p xs (setBit a x true)

private theorem parity_add (xs : List X) (a : X → Bool) :
    parity (fun z => p z ^^ r z) xs a = (parity p xs a ^^ parity r xs a) := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih =>
    simp only [parity, ih]
    exact (show ∀ b c d e : Bool, ((b ^^ c) ^^ (d ^^ e)) =
        ((b ^^ d) ^^ (c ^^ e)) from by decide) _ _ _ _

private theorem parity_congr (s xs : List X)
    (dep : ∀ a b : X → Bool, (∀ x ∈ s, a x = b x) → p a = p b)
    (a b : X → Bool) (h : ∀ x ∈ s, a x = b x) : parity p xs a = parity p xs b := by
  induction xs generalizing a b with
  | nil => exact dep a b h
  | cons x xs ih =>
    have step (bit : Bool) : ∀ y ∈ s, setBit a x bit y = setBit b x bit y := by
      intro y hy
      simp [setBit, h y hy]
    rw [parity, parity, ih _ _ (step false), ih _ _ (step true)]

private theorem parity_missing (s xs : List X)
    (dep : ∀ a b : X → Bool, (∀ x ∈ s, a x = b x) → p a = p b)
    (x : X) (hx : x ∈ xs) (miss : x ∉ s) (a : X → Bool) : parity p xs a = false := by
  induction xs generalizing a with
  | nil => simp at hx
  | cons y ys ih =>
    rcases List.mem_cons.mp hx with eq | ht
    · subst y
      have same : ∀ z ∈ s, setBit a x false z = setBit a x true z := by
        intro z hz
        have ne : z ≠ x := fun e => miss (e ▸ hz)
        simp [setBit, ne]
      rw [parity, parity_congr s ys dep _ _ same]
      simp
    · simp [parity, ih ht]

theorem even_of_degree (xs : List X) (nd : xs.Nodup) (lt : n < xs.length)
    (hp : Degree n p) (a : X → Bool) : parity p xs a = false := by
  induction hp with
  | localBit s hs dep =>
    by_cases hit : ∃ x ∈ xs, x ∉ s
    · obtain ⟨x, hx, miss⟩ := hit
      exact parity_missing s xs dep x hx miss a
    · have sub : ∀ x ∈ xs, x ∈ s := by
        intro x hx
        by_cases ok : x ∈ s
        · exact ok
        · exact False.elim (hit ⟨x, hx, ok⟩)
      have h := Test.count_hits xs s nd sub
      omega
  | add _ _ ih jh => rw [parity_add, ih, jh]; rfl

private theorem fixed_bit (xs : List X) (x : X) (hx : x ∉ xs)
    (a : X → Bool) (b : Bool) (h : a x = b)
    (e : ∀ z, z x = b → p z = r z) : parity p xs a = parity r xs a := by
  induction xs generalizing a with
  | nil => exact e a h
  | cons y ys ih =>
    have ne : x ≠ y := fun e => hx (List.mem_cons.mpr (.inl e))
    have miss : x ∉ ys := fun h' => hx (List.mem_cons.mpr (.inr h'))
    rw [parity, parity, ih miss _ (by simp [setBit, ne, h]), ih miss _ (by simp [setBit, ne, h])]

def allZero (xs : List X) (a : X → Bool) : Bool := xs.all (fun x => !(a x))

private theorem parity_zero (xs : List X) (a : X → Bool) :
    parity (fun _ => false) xs a = false := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih => simp [parity, ih]

theorem single_zero (xs : List X) (nd : xs.Nodup) (a : X → Bool) :
    parity (allZero xs) xs a = true := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨hn, nd'⟩ := List.nodup_cons.mp nd
    have no : parity (allZero (x :: xs)) xs (setBit a x false) =
        parity (allZero xs) xs (setBit a x false) := by
      apply fixed_bit xs x hn _ false (by simp [setBit])
      intro z h
      simp [allZero, h]
    have yes : parity (allZero (x :: xs)) xs (setBit a x true) =
        parity (fun _ => false) xs (setBit a x true) := by
      apply fixed_bit xs x hn _ true (by simp [setBit])
      intro z h
      simp [allZero, h]
    rw [parity, no, yes, ih nd', parity_zero]
    rfl

/-- On a cube where agreement of all pairs isolates the zero assignment,
    the sum of the per-pair depth caps covers the dimension. -/
theorem exchange_lower (ts : List (Test X × Test X)) (q : Nat)
    (cap : ∀ t ∈ ts, t.1.depth ≤ q ∧ t.2.depth ≤ q)
    (xs : List X) (nd : xs.Nodup)
    (isolates : ∀ a, agree ts a = allZero xs a) : xs.length ≤ ts.length*q := by
  by_cases le : xs.length ≤ ts.length*q
  · exact le
  have h := even_of_degree xs nd (Nat.lt_of_not_ge le) (degree_agree ts q cap) (fun _ => false)
  rw [show agree ts = allZero xs from funext isolates, single_zero xs nd] at h
  contradiction

#print axioms degree_agree
#print axioms exchange_lower
end PathBlocks.Exchange
