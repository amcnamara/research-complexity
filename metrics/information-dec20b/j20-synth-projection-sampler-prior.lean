import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LightProjection

-- u bounds the magnitudes in a row. Apply after the scalar tanh inequality.
theorem cubeBudget {x u : ℝ} (h : x ≤ u) :
    x^3 ≤ u*x^2 := by
  calc
    x^3 = x*x^2 := by ring
    _ ≤ u*x^2 := mul_le_mul_of_nonneg_right h (sq_nonneg _)

-- Use an upper bound b for both beta and one.
theorem tanhBudget {b d : ℝ} (hb : 1 ≤ b) (hd : 0 ≤ d)
    (h : b^2*d ≤ 1/4) : b*d + b^3*d^2 ≤ 5/16 := by
  have h1 : b*d ≤ 1/4 := by
    nlinarith [mul_le_mul_of_nonneg_right (show b ≤ b^2 by nlinarith) hd]
  have h2 := mul_le_mul h1 h (by nlinarith : 0 ≤ b^2*d) (by norm_num : (0:ℝ) ≤ 1/4)
  nlinarith

-- A field-aligned state loses only the negative projection energy.
theorem energy {a g u z B : ℝ} (h : a ≤ g) (hu : 0 ≤ u) (hz : z ≤ B) :
    (a-u/2)-(g-z/2) ≤ B/2 := by linarith

#print axioms cubeBudget
#print axioms tanhBudget
#print axioms energy
end LightProjection
