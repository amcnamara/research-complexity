import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeakBlocks

-- s chosen by s (2 - b) = b.
theorem affine (s b : ℝ) (h : s*(2-b) = b) :
    b/2+(1-b/2)*(-s) = 0 ∧ b/2+(1-b/2)*s = b := by
  constructor <;> linarith

-- Mixing the majority with an independent fair sign.
theorem dilute (p q w : ℝ) (h : w*(1-2*p) = 1-2*q) :
    w*p + (1-w)/2 = q := by
  linarith

theorem budget (s m l : ℝ) (h : s^2*l ≤ 2)
    (hl : 0 ≤ l) (hm : m^2 ≤ l+l^2*s^2) :
    3+6*s*m ≤ 18 := by
  have ha : 0 ≤ s^2*l := mul_nonneg (sq_nonneg s) hl
  have hb : (s^2*l)^2 ≤ 4 := by nlinarith
  have hc : (s*m)^2 ≤ 6 := by
    nlinarith [mul_le_mul_of_nonneg_left hm (sq_nonneg s)]
  nlinarith [sq_nonneg (s*m-5/2)]

#print axioms affine
#print axioms dilute
#print axioms budget
end WeakBlocks
