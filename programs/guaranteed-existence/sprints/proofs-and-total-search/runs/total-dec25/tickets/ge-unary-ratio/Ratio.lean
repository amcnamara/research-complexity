import Mathlib.Algebra.Order.Round
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Floor
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The rectangular correction at an assignment and the coefficient norm estimate.
The pivot construction, ordinary polynomial expansion and degree counts are separate. -/
namespace UnaryRatio

variable {I J F : Type}

-- The inputs g and h are evaluations of the two lists of signed columns.
theorem correction (s : Finset I) (t : Finset J) (g w : I → ℤ) (h : J → ℤ)
    (n : I → J → ℤ) (binary : ∑ i ∈ s, w i * g i = 1) :
    (∑ i ∈ s, (w i - ∑ j ∈ t, n i j * h j) * g i) +
      (∑ j ∈ t, (∑ i ∈ s, n i j * g i) * h j) = 1 := by
  simp only [sub_mul, Finset.sum_sub_distrib, Finset.sum_mul, binary]
  rw [Finset.sum_comm (s := t)]
  simp only [mul_assoc, mul_comm (h _) (g _), sub_add_cancel]

-- One estimate applies to each row and each column of the rectangle.
-- b is the exact target vector. In a row it is w_i times the constant polynomial.
-- In a column it is r_j times that polynomial.
theorem roundingCost (s : Finset I) (u : Finset F) (a : I → ℚ)
    (p : I → F → ℤ) (b : F → ℚ)
    (agree : ∀ f ∈ u, ∑ i ∈ s, a i * (p i f : ℚ) = b f) :
    ∑ f ∈ u, |b f - ((∑ i ∈ s, round (a i) * p i f : ℤ) : ℚ)| ≤
      (1/2 : ℚ) * ∑ i ∈ s, ∑ f ∈ u, |(p i f : ℚ)| := by
  rw [Finset.sum_comm (s := s), Finset.mul_sum]
  apply Finset.sum_le_sum
  intro f hf
  rw [← agree f hf, Int.cast_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  apply Finset.sum_le_sum
  intro i _
  rw [Int.cast_mul, ← sub_mul, abs_mul]
  exact mul_le_mul_of_nonneg_right (abs_sub_round (a i)) (abs_nonneg _)

#print axioms correction
#print axioms roundingCost
end UnaryRatio
