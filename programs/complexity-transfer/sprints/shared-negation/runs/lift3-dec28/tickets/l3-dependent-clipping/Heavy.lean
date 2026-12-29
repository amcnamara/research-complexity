import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace DependentClipping

/-- More than this many heavy arguments would exceed the entire capacity. -/
theorem fewHeavy (W l m : ℕ) (pos : 0 < l)
    (budget : m * (W / l + 1) ≤ W) : m < l := by
  by_contra! le
  have h := Nat.mul_le_mul_right (W / l + 1) le
  have rem := Nat.mod_lt W pos
  have eq := Nat.div_add_mod W l
  rw [Nat.mul_add, Nat.mul_one] at h
  omega

/-- A monotone cofactor needs the true coordinates only in positive polarity. -/
theorem cofactor {ι : Type} (F : (ι → Prop) → Prop)
    (inc : ∀ x y, (∀ i, x i → y i) → F x → F y) (actual : ι → Prop) :
    (∃ guess, (∀ i, guess i → actual i) ∧ F guess) ↔ F actual := by
  constructor
  · rintro ⟨guess, sub, ok⟩
    exact inc _ _ sub ok
  · intro ok
    exact ⟨actual, fun _ h => h, ok⟩

/-- Count all bin hits as one trial. -/
theorem sumHits (height s : ℕ) (terms : ℕ → ℕ) (inside : s < height)
    (single : ∀ j < height, j ≠ s → terms j = 0) :
    (∑ i ∈ Finset.range height, terms i) = terms s := by
  apply Finset.sum_eq_single_of_mem s (Finset.mem_range.mpr inside)
  intro j hj h
  exact single j (Finset.mem_range.mp hj) h

#print axioms fewHeavy
#print axioms cofactor
#print axioms sumHits
end DependentClipping
