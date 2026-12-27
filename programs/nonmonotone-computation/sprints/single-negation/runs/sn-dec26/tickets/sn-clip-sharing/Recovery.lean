import Std

/-! Semantics of the shared erasure circuit in recovery.md.
Each output sign is a proposition. A row for i lists the other positions
of a check that contains i. No decision on absence occurs in the update. -/

namespace ClipSharing

variable {I : Type}
abbrev Rails (I : Type) := I → Bool → Prop
abbrev Rows (I : Type) := I → List I → Prop

def seen (r : Rails I) (i : I) : Prop := ∃ b, r i b

def erased (r : Rails I) (i : I) : Prop := ¬ seen r i

/-- Take both possible output signs of a sum of available inputs. -/
def sums (r : Rails I) : List I → Bool → Prop
  | [], b => b = false
  | i :: rest, b => ∃ x y, r i x ∧ sums r rest y ∧ b = (x ^^ y)

def parity (word : I → Bool) : List I → Bool
  | [] => false
  | i :: rest => word i ^^ parity word rest

def update (rows : Rows I) (r : Rails I) : Rails I :=
  fun i b => r i b ∨ ∃ others, rows i others ∧ sums r others b

def run (rows : Rows I) (r : Rails I) : Nat → Rails I
  | 0 => r
  | t + 1 => run rows (update rows r) t

def truthful (word : I → Bool) (r : Rails I) :=
  ∀ i b, r i b → b = word i

def valid (rows : Rows I) (word : I → Bool) :=
  ∀ i others, rows i others → parity word others = word i

theorem sums_present (r : Rails I) (others : List I)
    (present : ∀ i ∈ others, seen r i) :
    ∃ b, sums r others b := by
  induction others with
  | nil => exact ⟨false, rfl⟩
  | cons i rest ih =>
    obtain ⟨x, hx⟩ := present i (by simp)
    obtain ⟨y, hy⟩ := ih (fun j hj => present j (by simp [hj]))
    exact ⟨x ^^ y, x, y, hx, hy, rfl⟩

theorem sums_true (word : I → Bool) (r : Rails I) (h : truthful word r)
    (others : List I) (b : Bool) (hb : sums r others b) :
    b = parity word others := by
  induction others generalizing b with
  | nil => exact hb
  | cons i rest ih =>
    obtain ⟨x, y, hx, hy, eq⟩ := hb
    rw [eq, h i x hx, ih y hy]
    rfl

theorem truthful_update (rows : Rows I) (word : I → Bool) (v : valid rows word)
    (r : Rails I) (h : truthful word r) :
    truthful word (update rows r) := by
  rintro i b (old | ⟨others, row, sum⟩)
  · exact h i b old
  · exact (sums_true word r h others b sum).trans (v i others row)

theorem truthful_run (rows : Rows I) (word : I → Bool) (v : valid rows word)
    (r : Rails I) (h : truthful word r) (t : Nat) :
    truthful word (run rows r t) := by
  induction t generalizing r with
  | zero => exact h
  | succ t ih => exact ih _ (truthful_update rows word v r h)

-- The following count is used only in the proof.
open Classical in
noncomputable def count (S : I → Prop) : List I → Nat
  | [] => 0
  | i :: rest => (if S i then 1 else 0) + count S rest

theorem smaller {S T : I → Prop} (subset : ∀ i, T i → S i) (xs : List I) :
    count T xs ≤ count S xs := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons i rest ih =>
    simp only [count]
    by_cases hi : T i
    · rw [if_pos hi, if_pos (subset i hi)]
      omega
    · rw [if_neg hi]
      omega

theorem strictly_smaller {S T : I → Prop} (subset : ∀ i, T i → S i) (xs : List I)
    (i : I) (mem : i ∈ xs) (old : S i) (new : ¬ T i) :
    count T xs < count S xs := by
  induction xs with
  | nil => simp at mem
  | cons j rest ih =>
    rcases List.mem_cons.mp mem with eq | later
    · subst j
      have := smaller subset rest
      simp only [count, if_pos old, if_neg new]
      omega
    · have aux := ih later
      simp only [count]
      by_cases hj : T j
      · rw [if_pos hj, if_pos (subset j hj)]
        omega
      · rw [if_neg hj]
        omega

/-- Every nonempty small subset is met in just one position by a check. -/
def smallChecks (rows : Rows I) (allPos : List I) (limit : Nat) : Prop :=
  ∀ S : I → Prop, count S allPos ≤ limit → (∃ i, S i) →
    ∃ i others, S i ∧ rows i others ∧ ∀ j ∈ others, ¬ S j

theorem progress (rows : Rows I) (allPos : List I) (covers : ∀ i, i ∈ allPos)
    (limit : Nat) (checks : smallChecks rows allPos limit)
    (r : Rails I) (few : count (erased r) allPos ≤ limit)
    (missing : ∃ i, erased r i) :
    count (erased (update rows r)) allPos < count (erased r) allPos := by
  obtain ⟨i, others, ei, row, alive⟩ := checks (erased r) few missing
  have avail : ∀ j ∈ others, seen r j :=
    fun j hj => Classical.byContradiction (alive j hj)
  obtain ⟨b, hb⟩ := sums_present r others avail
  have filled : seen (update rows r) i := ⟨b, Or.inr ⟨others, row, hb⟩⟩
  have subset : ∀ j, erased (update rows r) j → erased r j := by
    rintro j miss ⟨a, ha⟩
    exact miss ⟨a, Or.inl ha⟩
  exact strictly_smaller subset allPos i (covers i) ei (fun e => e filled)

/-- Arbitrary observations, including contradictory ones, become total. -/
theorem complete_run (rows : Rows I) (allPos : List I) (covers : ∀ i, i ∈ allPos)
    (limit : Nat) (checks : smallChecks rows allPos limit)
    (r : Rails I) (few : count (erased r) allPos ≤ limit)
    (t : Nat) (time : count (erased r) allPos ≤ t) :
    ∀ i, seen (run rows r t) i := by
  have persists : ∀ (u : Rails I) j, seen u j → seen (update rows u) j := by
    rintro u j ⟨b, hb⟩
    exact ⟨b, Or.inl hb⟩
  induction t generalizing r with
  | zero =>
    intro i
    apply Classical.byContradiction
    intro miss
    have := progress rows allPos covers limit checks r few ⟨i, miss⟩
    omega
  | succ t ih =>
    by_cases someMissing : ∃ i, erased r i
    · have := progress rows allPos covers limit checks r few someMissing
      exact ih _ (by omega) (by omega)
    · intro i
      have h : seen r i := Classical.byContradiction (fun e => someMissing ⟨i, e⟩)
      have keep : ∀ (u : Rails I) j, seen u i → seen (run rows u j) i := by
        intro u j
        induction j generalizing u with
        | zero => exact fun present => present
        | succ j ih' => exact fun present => ih' _ (persists u i present)
      exact keep r (t+1) h

theorem exact_run (rows : Rows I) (allPos : List I) (covers : ∀ i, i ∈ allPos)
    (limit : Nat) (checks : smallChecks rows allPos limit)
    (r : Rails I) (few : count (erased r) allPos ≤ limit)
    (t : Nat) (time : count (erased r) allPos ≤ t)
    (word : I → Bool) (v : valid rows word) (h : truthful word r) :
    ∀ i b, run rows r t i b ↔ b = word i := by
  intro i b
  constructor
  · exact truthful_run rows word v r h t i b
  · intro eq
    obtain ⟨a, ha⟩ := complete_run rows allPos covers limit checks r few t time i
    rw [eq, ← truthful_run rows word v r h t i a ha]
    exact ha

#print axioms truthful_run
#print axioms progress
#print axioms complete_run
#print axioms exact_run

end ClipSharing
