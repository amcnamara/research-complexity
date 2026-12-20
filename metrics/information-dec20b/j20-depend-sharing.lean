import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountSharing

/-- The elementary phase contraction at one conditional binary branch.
Here s is the squared sine of half the phase separation. -/
theorem branch (a b p q s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hs : 0 ≤ s) (hs' : s ≤ 1) (h : p+q=1) :
    (p*a+q*b)^2 - 4*p*q*a*b*s ≤
      (1-p*q*s)*(p*a^2+q*b^2) := by
  have h1 : p*a^2+q*b^2 ≤ (a+b)^2 := by
    have h2 : a^2+b^2 = (p+q)*(a^2+b^2) := by rw [h, one_mul]
    nlinarith [mul_nonneg ha hb, mul_nonneg hp (sq_nonneg b), mul_nonneg hq (sq_nonneg a)]
  have h3 : s*(p*a^2+q*b^2) ≤ (a-b)^2 + 4*a*b*s := by
    nlinarith [mul_le_mul_of_nonneg_left h1 hs,
      mul_nonneg (sub_nonneg.mpr hs') (sq_nonneg (a-b))]
  have h4 := mul_le_mul_of_nonneg_left h3 (mul_nonneg hp hq)
  have h5 : (p*a+q*b)^2 + p*q*(a-b)^2 = p*a^2+q*b^2 := by
    calc
      _ = (p+q)*(p*a^2+q*b^2) := by ring
      _ = _ := by rw [h, one_mul]
  linarith

/-- At least one phase tested by the two possible directions is large. -/
theorem angle (x y : ℝ) :
    Real.sin (x-y)^2 ≤ 2*(Real.sin x^2+Real.sin y^2) := by
  rw [Real.sin_sub]
  have h (a b : ℝ) : (Real.sin a * Real.cos b)^2 ≤ Real.sin a ^ 2 := by
    rw [mul_pow]
    nlinarith [mul_nonneg (sq_nonneg (Real.sin a)) (sq_nonneg (Real.sin b)),
      congrArg (fun t : ℝ => Real.sin a^2*t) (Real.sin_sq_add_cos_sq b)]
  rw [mul_comm (Real.cos x) (Real.sin y)]
  nlinarith [h x y, h y x,
    sq_nonneg (Real.sin x * Real.cos y + Real.sin y * Real.cos x)]

/-- The chosen split recovers a quarter of the cubic moment, plus
products of proper means. -/
theorem mask (a b c ab ac bc abc : ℝ) :
    (abc+a*bc-b*ac-c*ab-ab*c-ac*b+bc*a+abc)/8 =
      (abc+a*bc-b*ac-c*ab)/4 := by ring

#print axioms branch
#print axioms angle
#print axioms mask
end CountSharing
