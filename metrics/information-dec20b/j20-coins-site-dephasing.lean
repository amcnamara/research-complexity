import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SiteDephasing

/-- From z' = -4 θ x and x' = θ z - x, eliminate the real coherence x. -/
theorem eliminate (θ z x z₁ z₂ x₁ : ℝ) (h : z₁ = -4*θ*x)
    (g : x₁ = θ*z - x) (f : z₂ = -4*θ*x₁) :
    z₂ + z₁ + 4*θ^2*z = 0 := by
  rw [h, f, g]
  ring

/-- Volterra estimate for integer t ≥ 1, with b the transient and I the convolution. -/
theorem firstOrder (p a t b I q : ℝ) (hp : 0 ≤ p) (ht : 1 ≤ t)
    (hlo : p ≤ a) (hhi : a ≤ 4*p) (hclose : a-p ≤ 4*p^2)
    (hb : 0 ≤ b) (hb' : b ≤ 1) (hI : 0 ≤ I) (hI' : I ≤ 4*p*t^2)
    (eq : q = 2*a*(t-b)-4*a*I) :
    |q-2*p*t| ≤ 8*p+64*(p*t)^2 := by
  have ha := hp.trans hlo
  have ht' : 0 ≤ t := by linarith
  have B := mul_le_mul hhi hb' hb (by linarith : 0 ≤ 4*p)
  have U := mul_le_mul hhi hI' hI (by linarith : 0 ≤ 4*p)
  have V := mul_le_mul_of_nonneg_right hclose ht'
  have W := mul_le_mul_of_nonneg_left (show t ≤ t^2 by nlinarith) (sq_nonneg p)
  rw [eq]
  apply abs_le.mpr
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right hlo ht']
  · nlinarith [mul_nonneg ha hb, mul_nonneg ha hI, sq_nonneg (p*t)]

/-- Bound the weighted coefficient norm from the integral equation. -/
theorem contraction (A N : ℝ) (ha : A ≤ 1/32) (hn : 0 ≤ N)
    (hq : N ≤ 2*A+4*A*N) : N ≤ 1/14 := by
  nlinarith [mul_le_mul_of_nonneg_right ha hn]

#print axioms eliminate
#print axioms firstOrder
#print axioms contraction
end SiteDephasing
