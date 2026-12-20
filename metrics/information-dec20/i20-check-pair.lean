import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairReview
/-- The sign tilt cannot improve the local dual value, including
a sign of zero mass. The loss K controls the cost on the more
frequent sign, whose threshold is lower. -/
theorem centered (x u K L E : ℝ) (hu : 0 ≤ u)
    (asym : L ≤ K) (mean : 8/3*x^2 ≤ (K+L)/2) (sign : u^2 ≤ E) :
    (1/2+u)*(8/5*x-K) + (1/2-u)*(-8/5*x-L) - E ≤ -(8/75)*x^2 := by
  linarith only [mean, sign, mul_nonneg hu (sub_nonneg.mpr asym),
    sq_nonneg (u-8/5*x)]

/-- Numerator of the second derivative of k/s - 2s for s'=k.
dk is nonpositive and ddk is nonnegative below one half. -/
theorem curvature (s k dk ddk : ℝ) (hs : 0 < s) (hk : 0 < k)
    (hd : dk ≤ 0) (hdd : 0 ≤ ddk) :
    0 < ddk*s^2 - 3*k*dk*s + 2*k^3 - 2*dk*s^3 := by
  have h₁ := mul_nonneg hdd (sq_nonneg s)
  have h₂ := mul_nonpos_of_nonneg_of_nonpos (mul_pos hk hs).le hd
  have h₃ := mul_nonpos_of_nonneg_of_nonpos (pow_pos hs 3).le hd
  linarith only [h₁, h₂, h₃, pow_pos hk 3]

/-- Arbitrary pair of report coordinates. Each response row is
B_i + (θ-t) d_i. The correction removes its covariance exactly. -/
theorem covariance (a b d e θ : ℝ) :
    (1+θ)/2 * ((a+(θ-1)*d)*(b+(θ-1)*e) - (1-θ)*d*e) +
    (1-θ)/2 * ((a+(θ+1)*d)*(b+(θ+1)*e) - (1+θ)*d*e) = a*b := by
  ring

#print axioms centered
#print axioms curvature
#print axioms covariance
end PairReview
