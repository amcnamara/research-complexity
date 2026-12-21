import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SmoothTail

theorem residualRotation (a b h z : ℝ) (unit : a^2 + b^2 = 1) :
    b * (a*h + b*z) + a * (-b*h + a*z) = z := by
  calc
    _ = (a^2+b^2)*z := by ring
    _ = z := by rw [unit, one_mul]

theorem cosExcess (p q c : ℝ) :
    (q + c*(p+p*q^4)/2) - (1+c*p*q)*q =
    c*p*(1-q^2)^2/2 := by ring

theorem cosGap (p q c u e : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hl : q < 1) (hc : 0 < c)
    (tilt : (1+c*p*q)*u = q + c*(p+p*q^4)/2)
    (test : u ≤ q + 2*e) :
    0 < c*p*(1-q^2)^2 ∧ c*p*(1-q^2)^2 ≤ 4*e*(1+c*p*q) := by
  have hpos : 0 < 1+c*p*q := add_pos zero_lt_one (mul_pos (mul_pos hc hp) hq)
  have hsq : 0 < 1-q^2 := by nlinarith
  have h := cosExcess p q c
  rw [← tilt] at h
  constructor
  · exact mul_pos (mul_pos hc hp) (pow_pos hsq 2)
  · nlinarith only [h, mul_le_mul_of_nonneg_left test hpos.le]

#print axioms residualRotation
#print axioms cosExcess
#print axioms cosGap
end SmoothTail
