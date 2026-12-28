import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace DecisionMass
open Finset

/-- Row i is the conditional time distribution of listed name i.
Each row can come from a different experiment. -/
structure Readings (q r : ℕ) where
  p : Fin q → Fin r → ℝ
  pos : ∀ i t, 0 ≤ p i t
  total : ∀ i, ∑ t, p i t = 1
  first : Fin q → Fin r
  appears : ∀ i, p i (first i) ≠ 0
  earliest : ∀ i t, p i t ≠ 0 → first i ≤ t
  pair : ∀ i j, i < j → ∃ t, t < first j ∧ p i t ≠ 0

namespace Readings
variable {q r : ℕ} (R : Readings q r)

theorem ordered : StrictMono R.first := by
  intro i j hij
  obtain ⟨t, ht, hp⟩ := R.pair i j hij
  exact lt_of_le_of_lt (R.earliest i t hp) ht

theorem spent (i : Fin q) (u : Fin r) (full : R.p i u = 1) :
    ∀ t, R.p i t ≠ 0 → t = u := by
  have h := sum_erase_add univ (R.p i) (mem_univ u)
  rw [R.total, full, add_eq_right] at h
  intro t hit
  by_contra ne
  have le := single_le_sum (f := R.p i) (s := univ.erase u)
    (fun k _ => R.pos i k) (mem_erase.mpr ⟨ne, mem_univ _⟩)
  exact hit (le_antisymm (le.trans h.le) (R.pos i t))

def settled (n : ℕ) : Prop :=
  ∀ i, (R.first i).val < n → R.p i (R.first i) = 1

/-- Earlier columns have used up their rows. A new hit must be a first hit. -/
theorem newHit (t : Fin r) (h : R.settled t.val)
    (i : Fin q) (hit : R.p i t ≠ 0) : R.first i = t := by
  rcases (R.earliest i t hit).eq_or_lt with e | lt
  · exact e
  · exact (R.spent i _ (h i lt) t hit).symm

/-- When all hits at a compulsory time are from a single name, its whole
row mass must occur there. The competing hypothesis is a fractional row. -/
theorem column (t : Fin r) (h : R.settled t.val)
    (sat : ∑ i, R.p i t = 1) (i : Fin q) (hi : R.first i = t) :
    R.p i t = 1 := by
  rw [sum_eq_single i] at sat
  · exact sat
  · intro j _ ne
    by_contra hit
    exact ne (R.ordered.injective ((R.newHit t h j hit).trans hi.symm))
  · simp

/-- good n represents the actual prefix through n rows, following the
entries whose first times are below n. A true prefix makes the next tick
quiet or compulsory. In the latter case advancement needs an identified
entry and the absence of any competing hit. -/
theorem run (good : ℕ → Prop) (init : good 0)
    (step : ∀ t : Fin r, good t.val →
      ((∀ i, R.p i t = 0) ∧ good (t.val + 1)) ∨
      ((∑ i, R.p i t = 1) ∧
        (∀ i, R.p i t ≠ 0 → (∀ j, R.p j t ≠ 0 → j = i) → good (t.val + 1)))) :
    good r ∧ ∀ i, R.p i (R.first i) = 1 := by
  have advance : ∀ n ≤ r, good n ∧ R.settled n := by
    intro n hn
    induction n with
    | zero => exact ⟨init, by intro i hi; omega⟩
    | succ n ih =>
      obtain ⟨g, done⟩ := ih (by omega)
      let t : Fin r := ⟨n, hn⟩
      rcases step t g with ⟨silent, next⟩ | ⟨sat, next⟩
      · refine ⟨next, ?_⟩
        intro i hi
        rcases Nat.lt_succ_iff_lt_or_eq.mp hi with lt | e
        · exact done i lt
        · have eq : R.first i = t := Fin.ext e
          exact False.elim (R.appears i (eq.symm ▸ silent i))
      · have ex : ∃ i, R.p i t ≠ 0 := by
          by_contra! allZero
          simp [allZero] at sat
        obtain ⟨i, hit⟩ := ex
        have one : ∀ j, R.p j t ≠ 0 → j = i := by
          intro j hj
          exact R.ordered.injective ((R.newHit t done j hj).trans (R.newHit t done i hit).symm)
        refine ⟨next i hit one, ?_⟩
        intro j hj
        rcases Nat.lt_succ_iff_lt_or_eq.mp hj with lt | e
        · exact done j lt
        · have eq : R.first j = t := Fin.ext e
          rw [eq]
          exact R.column t done sat j eq
  obtain ⟨g, done⟩ := advance r le_rfl
  exact ⟨g, fun i => done i (R.first i).isLt⟩

end Readings
end DecisionMass

#print axioms DecisionMass.Readings.ordered
#print axioms DecisionMass.Readings.spent
#print axioms DecisionMass.Readings.newHit
#print axioms DecisionMass.Readings.column
#print axioms DecisionMass.Readings.run
