import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace TiltProjection
open scoped RealInnerProductSpace

/-- A small loss in the noisy mean can be charged to the projection signal.
    B is the projection minus its diagonal blocks. -/
theorem shift {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (w z : V) (s r : ℝ) (hw : ‖w‖^2 ≤ s) (hz : ‖z‖^2 ≤ s/40 + r)
    (e : ℝ) (he : -‖z‖^2 ≤ e) :
    5*s/8 - 5*r ≤ s + 2*⟪w,z⟫ + e := by
  have h : -⟪w,z⟫ ≤ ‖w‖ * ‖z‖ := by
    simpa using real_inner_le_norm (-w) z
  nlinarith [sq_nonneg (‖w‖ - 4*‖z‖)]

/-- The negative projection absorbs the variance penalty. p and d are
    quadratic forms on the fluctuation of the conditional mean. -/
theorem absorb (t C p d u r : ℝ)
    (ht : 0 ≤ t) (hc : 0 ≤ C) (small : 4*C*t ≤ 1)
    (hp : 0 ≤ p) (hd : 0 ≤ d)
    (variance : r ≤ 2*u + 4*p + 4*d) :
    -t*(p-d) + C*t^2*r ≤ 2*C*t^2*u + 2*t*d := by
  have h : 0 ≤ C*t^2 := mul_nonneg hc (sq_nonneg _)
  linarith [mul_le_mul_of_nonneg_left variance h,
    mul_le_mul_of_nonneg_right small (mul_nonneg ht (add_nonneg hp hd))]

/-- If the local mean error is of order b^2 and the field Hessian
    vanishes at uniform, the third order remainder is affordable. -/
theorem localParity (x b : ℝ) (hb : 0 ≤ b) (small : b ≤ 1) :
    (x+b^2)^2 + b^2*(x+b^2) + b^3 ≤ 3*x^2 + 6*b^3 := by
  nlinarith [sq_nonneg (x-b^2), sq_nonneg x,
    mul_nonneg (sub_nonneg.mpr small) (show 0 ≤ b^3 from pow_nonneg hb 3)]

#print axioms shift
#print axioms absorb
#print axioms localParity
end TiltProjection
