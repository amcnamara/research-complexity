import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace SpectralProfile

-- Chain rule estimate using noise of variance s.  e bounds
-- initial deficit plus frame dimension, and s^2 t = e.
theorem posteriorCharge (d m i e s t : ℝ)
    (hs : 0 < s) (h : s^2*t = e) (hd : d ≤ e)
    (hm : m ≤ 4*e) (hi : 2*s*i ≤ m) :
    d+i ≤ (s^2 + 2*s)*t := by
  have h' : i ≤ 2*s*t := by
    apply le_of_mul_le_mul_left _ (show 0 < 2*s by linarith)
    nlinarith only [h, hm, hi]
  nlinarith only [hd, h, h']

-- The observation likelihood gives a quadratic update for every fixed observation.
theorem posterior (q c y s : ℝ) :
    q-s*(y-c)^2 = q-s*y^2+(2*s*y)*c-s*c^2 := by ring

-- The reweighted prior for the head, conditioned by a Gaussian sum profile.
theorem completion (b c h z : ℝ) (hb : 0 < b) (hc : 0 < c) :
    z^2/b + c*(h+z)^2 =
    (1+c*b)/b * (z+c*b*h/(1+c*b))^2 + c*h^2/(1+c*b) := by
  have hp : 0 < 1+c*b := by nlinarith
  field_simp
  ring

-- The conditional test accepts with target mass p, at most q for each
-- conditional translated noise, regardless of head reweighting.
theorem pointTest (p q x u v : ℝ) (hv : 0 ≤ v) (hx : x ≤ q) :
    p*u-q*v ≤ p*u-x*v := by
  linarith only [mul_le_mul_of_nonneg_right hx hv]

-- Conditional splitting kernel on a noisy location z with mean c
-- and total variance v. The second noise w has variance 1.
theorem splitMean (z c u v w : ℝ) (hv : 0 < v) :
    (z - ((u/v)*z+w)) - ((v-u)/v)*c =
    ((v-u)/v)*(z-c) - w := by
  field_simp
  ring

theorem splitCovariance (u v : ℝ) (hv : 0 < v) :
    (u/v)^2*v + u*(v-u)/v = u ∧
    ((v-u)/v)^2*v + u*(v-u)/v = v-u ∧
    u/v*((v-u)/v)*v - u*(v-u)/v = 0 := by
  constructor
  · field_simp
    ring
  constructor
  · field_simp
    ring
  · field_simp
    ring

#print axioms splitMean
#print axioms splitCovariance
#print axioms posteriorCharge
#print axioms posterior
#print axioms completion
#print axioms pointTest
end SpectralProfile
