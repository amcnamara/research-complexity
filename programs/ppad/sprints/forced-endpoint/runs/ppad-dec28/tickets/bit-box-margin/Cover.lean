import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Order.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The geometric inputs to the estimate are a cover and two capacities.
The population is unsigned, the charge may have either sign. -/

namespace BoxMargin
open Finset
variable {I : Type}

theorem sameSign (s : Finset I) (z : I → ℤ)
    (agree : (∀ i ∈ s, 0 ≤ z i) ∨ (∀ i ∈ s, z i ≤ 0)) :
    ∑ i ∈ s, |z i| = |∑ i ∈ s, z i| := by
  rcases agree with h | h
  · rw [abs_of_nonneg (sum_nonneg h)]
    exact sum_congr rfl fun i hi => abs_of_nonneg (h i hi)
  · rw [abs_of_nonpos (sum_nonpos h), ← sum_neg_distrib]
    exact sum_congr rfl fun i hi => abs_of_nonpos (h i hi)

theorem difference (l r : ℤ) (total : l+r = 1) :
    |r-l| = |l|+|r| ∧ (0 < r-l ↔ 0 < r) := by
  rcases le_or_gt r 0 with h|h
  · rw [abs_of_nonpos (show r-l ≤ 0 by omega), abs_of_nonneg (show 0 ≤ l by omega),
        abs_of_nonpos h]
    omega
  · rw [abs_of_nonneg (show 0 ≤ r-l by omega), abs_of_nonpos (show l ≤ 0 by omega),
        abs_of_nonneg (by omega : 0 ≤ r)]
    omega

theorem cover [DecidableEq I] (occ charged : Finset I) (near : I → Finset I)
    (pop mass : I → ℕ) (S L : ℕ)
    (hit : occ ⊆ charged.biUnion near)
    (area : ∀ i ∈ charged, (near i).card ≤ L^2)
    (cap : ∀ i ∈ occ, pop i ≤ 2*S^2)
    (unit : ∀ i ∈ charged, 1 ≤ mass i) :
    ∑ i ∈ occ, pop i ≤ 2*S^2*L^2 * ∑ i ∈ charged, mass i := by
  have hc : occ.card ≤ charged.card * L^2 :=
    (card_le_card hit).trans (card_biUnion_le_card_mul charged near (L^2) area)
  have hm : charged.card ≤ ∑ i ∈ charged, mass i := by
    simpa using (sum_le_sum unit)
  calc
    _ ≤ ∑ _i ∈ occ, 2*S^2 := sum_le_sum cap
    _ = occ.card * (2*S^2) := by simp
    _ ≤ ((∑ i ∈ charged, mass i) * L^2) * (2*S^2) :=
      Nat.mul_le_mul_right _ (hc.trans (Nat.mul_le_mul_right _ hm))
    _ = _ := by ring

/-- With t boxes per side per half, a central box of an L by L square
covers the square in radius R, also for the clipped even case. -/
theorem center (i L R : ℕ) (hi : i < L) (h : L ≤ 2*R+1) :
    i ≤ (L-1)/2 + R ∧ (L-1)/2 ≤ i + R := by
  omega

#print axioms sameSign
#print axioms difference
#print axioms cover
#print axioms center
end BoxMargin
