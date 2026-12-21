import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixingGapRate

/-- Absorb the error due to removing every crossing at a stable link. -/
theorem absorb (H m a : ℝ) (hn : 0 ≤ H) (ha : a ≤ 1/2)
    (h : H ≤ m+a*H) : H ≤ 2*m := by
  nlinarith [mul_le_mul_of_nonneg_right ha hn]

/-- Rescaling a single consecutive weight ratio. -/
theorem clip (a b : ℝ) (hp : 0 < b) :
    a = (a/b)*b := by rw [div_mul_cancel₀ _ hp.ne']

/-- In the Poisson estimate, y is a sign. -/
theorem squares (x z y : ℝ) (sign : y*y = 1) :
    z^2-x^2 = (z-y*x)*(z+y*x) := by
  nlinarith [congrArg (fun a : ℝ => a*x*x) sign]

/-- Second moment of the diagonal mode under the endpoint iid sign law,
    after clearing the denominator. -/
theorem diagonal (a s m : ℝ) :
    ((a+s)^2*(1-m)+(a-s)^2*(1+m))/2 =
      s^2*(1-m^2)+(a-m*s)^2 := by ring

/-- h is the reciprocal square root of the time scale.
    Take the same constant c for both moment recurrences. -/
theorem mixed (E R U V c h : ℝ) (hc : 0 ≤ c) (hr : 0 ≤ R) (hh : 0 ≤ h)
    (first : U ≤ (1+c*h^2)*E+c*h*R)
    (second : V ≤ 3/4*R+c*h*E) :
    U+4*c*h*V ≤ (1+(c+4*c^2)*h^2)*(E+4*c*h*R) := by
  have hch := mul_nonneg hc hh
  have step := mul_le_mul_of_nonneg_left second hch
  have t := mul_nonneg (mul_nonneg (add_nonneg hc
    (mul_nonneg (show (0:ℝ) ≤ 4 by norm_num) (sq_nonneg c))) (sq_nonneg h))
    (mul_nonneg hch hr)
  nlinarith

#print axioms absorb
#print axioms clip
#print axioms squares
#print axioms diagonal
#print axioms mixed
end MixingGapRate
