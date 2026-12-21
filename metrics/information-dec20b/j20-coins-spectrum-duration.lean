import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpectrumDuration
open Real

/-- One mode contributes its weighted cosine to the second difference. -/
theorem difference (u x : ℝ) :
    (sin (u+x)^2 + sin (u-x)^2 - 2*sin u^2)/2 = sin x^2*cos (2*u) := by
  rw [sin_add, sin_sub, cos_two_mul]
  have h : cos x ^ 2 = 1-sin x ^ 2 := by linarith [sin_sq_add_cos_sq x]
  have g : cos u ^ 2 = 1-sin u ^ 2 := by linarith [sin_sq_add_cos_sq u]
  ring_nf
  rw [h, g]
  ring

/-- Uniform cost of clipping a small positive atom. -/
theorem clipped (p b : ℝ) (hp : 0 < p) (hb : 0 < b) :
    p*log (b/p) ≤ b / exp 1 := by
  have he := exp_pos (1:ℝ)
  have hl := log_le_sub_one_of_pos (div_pos (div_pos hb hp) he)
  rw [log_div (div_pos hb hp).ne' he.ne', log_exp] at hl
  have h : log (b/p) ≤ b/p/exp 1 := by linarith
  calc
    _ ≤ p*(b/p/exp 1) := mul_le_mul_of_nonneg_left h hp.le
    _ = b / exp 1 := by rw [← mul_div_assoc, mul_div_cancel₀ _ hp.ne']

#print axioms difference
#print axioms clipped
end SpectrumDuration
