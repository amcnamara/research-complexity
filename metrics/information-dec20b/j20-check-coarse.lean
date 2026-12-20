import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Real

namespace ListComparison

theorem shift (r : ℝ) : r^2 ≤ sinh r ^ 2 := by
  rcases le_total 0 r with h | h
  · exact pow_le_pow_left₀ h (self_le_sinh_iff.mpr h) 2
  · have hh := self_le_sinh_iff.mpr (neg_nonneg.mpr h)
    rw [sinh_neg] at hh
    nlinarith

/-- Roots of masses take the form c*exp r and c*exp (-r).
Their log mass difference is 4*r. -/
theorem mass (c r : ℝ) :
    (c*exp r)*(c*exp (-r))*(4*r)^2 ≤
    4*(c*exp r - c*exp (-r))^2 := by
  have h := mul_le_mul_of_nonneg_left (shift r) (sq_nonneg c)
  rw [Real.sinh_eq] at h
  rw [show (c*exp r)*(c*exp (-r)) = c^2 by
        rw [mul_mul_mul_comm, ← Real.exp_add, add_neg_cancel, Real.exp_zero]
        ring]
  nlinarith only [h]

theorem unnormalized (a b u v : ℝ) :
    (a*u-b*v)^2 = (a-b)*(a*u^2-b*v^2)+a*b*(u-v)^2 := by ring

theorem concatenate (a b s t c d K : ℝ)
    (h₁ : a ≤ K*s) (h₂ : b ≤ K*t)
    (hc : 0 ≤ c) (hd : c ≤ d) (hK : 0 ≤ K) (ht : 0 ≤ t) :
    a+c*b ≤ K*(s+d*t) := by
  nlinarith only [h₁, mul_le_mul_of_nonneg_left h₂ hc,
    mul_le_mul_of_nonneg_right hd (mul_nonneg hK ht)]

#print axioms shift
#print axioms mass
#print axioms unnormalized
#print axioms concatenate

end ListComparison
