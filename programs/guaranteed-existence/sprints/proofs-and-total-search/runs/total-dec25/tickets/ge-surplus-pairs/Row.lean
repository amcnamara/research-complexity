import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Pointwise bound for the row mean square before two slots are deleted. -/
namespace PairLift

/-- e is twice the pair density, z is reciprocal block size, t is the
fraction of denied singleton holes. -/
theorem row_square (e z t : ℝ) (he : 0 ≤ e) (he' : e ≤ 1/8) (hz : z ≤ e)
    (ht : 0 ≤ t) :
    (1+3*e^2)*(1-t)^2 + (2*(1-e)+4*e*(1+e)^2)*t*(1-t) +
      16*e*(1+e)^2*z*t^2 ≤ 1+4*e^2+5*e^3 := by
  have eb : (1+e)^2 ≤ 81/64 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr he') (show 0 ≤ 17/8+e by linarith)]
  have ub : 16*e*(1+e)^2*z ≤ (81/4)*e^2 := by
    nlinarith only [mul_nonneg (mul_nonneg he (sq_nonneg (1+e))) (sub_nonneg.mpr hz),
      mul_nonneg (sq_nonneg e) (sub_nonneg.mpr eb)]
  have hq : -2*e-5*e^2-4*e^3+16*e*(1+e)^2*z ≤ 0 := by
    nlinarith only [ub, he, mul_nonneg he (sub_nonneg.mpr he'), mul_nonneg he (sq_nonneg e)]
  have hl : 2*e+2*e^2+4*e^3 ≤ 2*(e+2*e^2) := by
    nlinarith only [sq_nonneg e, mul_nonneg (sq_nonneg e) (sub_nonneg.mpr he')]
  have hc : (e+2*e^2)^2 ≤ e^2+5*e^3 := by
    nlinarith only [mul_nonneg he (sq_nonneg e),
      mul_nonneg (mul_nonneg he (sq_nonneg e)) (sub_nonneg.mpr he')]
  nlinarith only [hc, mul_nonpos_of_nonpos_of_nonneg hq (sq_nonneg t),
    mul_le_mul_of_nonneg_right hl ht, sq_nonneg (t-(e+2*e^2))]

#print axioms row_square
end PairLift
