import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CapacityEndpoint

/-- After summing over signals, the linear terms weighted by q vanish.
This identity isolates both cancelling terms before averaging. -/
theorem cancel (q rho L L' B B' : ℝ) :
    -((1-q)*(L+B) + q*(L'+B')) =
    (q/rho - 1)*L - (1-q)*B - q*B' -
      q*((1/rho-1)*L+L') := by
  simp only [div_eq_mul_inv]
  ring

/-- The loss x*y - e*B gets at most a quadratic improvement if
the score is controlled by a divergence, y² ≤ k*B. -/
theorem loss (x y e k B : ℝ) (hp : 0 < k)
    (h : y^2 ≤ k*B) :
    4*e*(x*y-e*B) ≤ k*x^2 := by
  apply le_of_mul_le_mul_left _ hp
  have h' := mul_le_mul_of_nonneg_left h (sq_nonneg (2*e))
  nlinarith only [h', sq_nonneg (k*x - 2*e*y)]

/-- The penalty a² times a mass d ≤ k sqrt(g) is absorbed up
to order a⁴ at every prior, using g for the capacity gap. -/
theorem pay (a d k g : ℝ) (h : d^2 ≤ k^2*g) (hk : 0 < k) :
    2*a^2*d ≤ g + k^2*a^4 := by
  apply le_of_mul_le_mul_left _ (mul_pos hk hk)
  nlinarith only [h, sq_nonneg (d-k^2*a^2)]

/-- The common-signal amplitude is u = v³, with perturbation a = c*v.
A single small c pays for every adverse gap on the inactive rows. -/
theorem saving (v c L K : ℝ) (hc : 2*K*c^3 ≤ L) (pos : 0 ≤ c) :
    L*c*v^4 ≤ 2*(L*v^3*(c*v)-K*(c*v)^4) := by
  nlinarith only [mul_le_mul_of_nonneg_right hc (mul_nonneg pos (sq_nonneg (v^2)))]

#print axioms cancel
#print axioms loss
#print axioms pay
#print axioms saving
end CapacityEndpoint
