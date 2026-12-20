import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Finset
namespace PolynomialMix

/-- x,y are the lengths of the small-mode and complementary pieces.
The cluster adjustment annihilates the small modes up to error e. -/
theorem damp {x y e c t l S R : ℝ}
    (ht : 4*t ≤ c) (he : 0 ≤ e)
    (hl : 0 ≤ l) (hu : l ≤ 1) (accuracy : 4*e ≤ l*c)
    (full : c/2*y^2 - 2*t*y^2 - e*(x^2+2*x*y) ≤ S)
    (diag : c/2*(x^2+y^2) ≤ R) :
    0 ≤ (1-l)*S + l*R := by
  have hxy : 0 ≤ x^2 + y^2 := by positivity
  have hs : -2*e*(x^2+y^2) ≤ S := by
    nlinarith only [full, mul_le_mul_of_nonneg_right ht (sq_nonneg y),
      mul_nonneg he (sq_nonneg (x-y)), mul_nonneg he (sq_nonneg y)]
  have hse : -2*e*(x^2+y^2) ≤ (1-l)*S := by
    nlinarith only [mul_le_mul_of_nonneg_left hs (sub_nonneg.mpr hu),
      mul_nonneg hl (mul_nonneg he hxy)]
  nlinarith only [hse, mul_le_mul_of_nonneg_left diag hl,
    mul_le_mul_of_nonneg_right accuracy hxy]

/-- The compensation weights sum to one in each changed block row.
The two off-diagonal coefficients have total score cost at most a*t
per row, with the half factor for counting unordered edges. -/
theorem compensate {I : Type*} [Fintype I] (w A B : I → ℝ) (a t : ℝ)
    (ht : 0 ≤ t) (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1)
    (ha : ∀ i, |A i| ≤ a) (hb : ∀ i, |B i| ≤ a) :
    ∑ i, (w i*t*(|A i|+|B i|)/2) ≤ a*t := by
  calc
    _ ≤ ∑ i, w i*(a*t) := by
      refine sum_le_sum fun i _ => ?_
      nlinarith only [mul_le_mul_of_nonneg_left (add_le_add (ha i) (hb i))
        (mul_nonneg (hw i) ht)]
    _ = a*t := by rw [← sum_mul, hs, one_mul]

#print axioms damp
#print axioms compensate
end PolynomialMix
