import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PassiveInputs

/-- Marginal equality under honest sampling separates the substituted cuts. -/
theorem shift (w η μ : ℝ) (hw : w ≤ 1/2) (h : 0 ≤ η) :
    η/4 ≤ ((1-w)*(η/2)+w*μ) - w*μ := by
  nlinarith

/-- When an update is made the new running sign is the innovation. -/
theorem update (s x : ℝ) (hs : s^2 = 1) (hx : x^2 = 1) :
    s*(s*x) = x ∧ (s*x)*x = s := by
  constructor
  · rw [← mul_assoc, ← pow_two, hs, one_mul]
  · rw [mul_assoc, ← pow_two, hx, mul_one]

/-- Triple moments detect the reset with a margin. -/
theorem detect (t e x : ℝ) (ht : 0 < t) (h : t ≤ 1/4)
    (he : |e-x| ≤ t^2/8) :
    (x ≤ t^3 → e < t^2/2) ∧ (t^2 ≤ x → t^2/2 < e) := by
  rw [abs_le] at he
  have pos := pow_pos ht 2
  constructor <;> intro hm <;> nlinarith [mul_le_mul_of_nonneg_right h pos.le]

theorem sumLoss (n t err miss w : ℝ) (ht : 0 ≤ t)
    (bad : n/5 ≤ miss) (weighted : miss - n/10 ≤ w)
    (drop : w*t/8 ≤ err) : n*t/80 ≤ err := by
  have lower : n/10 ≤ w := by linarith
  linarith [mul_le_mul_of_nonneg_right lower ht]

#print axioms shift
#print axioms update
#print axioms detect
#print axioms sumLoss
end PassiveInputs
