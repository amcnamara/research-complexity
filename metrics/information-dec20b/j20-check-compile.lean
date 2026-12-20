import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CompilerCheck

/-- Relative entropy with a linear mass correction on each positive root. -/
theorem corrected (a b L : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hl : 0 ≤ L) (hc : Real.log (a / b) ≤ L) :
    2 * a^2 * Real.log (a / b) - a^2 + b^2 ≤ (3 + 2 * L) * (a - b)^2 := by
  have ht : b * Real.log (a / b) ≤ a - b := by
    have hh := mul_le_mul_of_nonneg_left
      (Real.log_le_sub_one_of_pos (div_pos ha hb)) hb.le
    rwa [mul_sub, mul_one, mul_div_cancel₀ _ hb.ne'] at hh
  rcases le_total a b with hab | hba
  · have hz : 2 * a^2 * Real.log (a / b) - a^2 + b^2 ≤ 3 * (a - b)^2 := by
      apply le_of_mul_le_mul_left _ hb
      nlinarith only [mul_le_mul_of_nonneg_left ht (sq_nonneg a),
        mul_nonneg (sub_nonneg.mpr hab) (sq_nonneg (a - b))]
    exact hz.trans (mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg _))
  · have hpos : 0 ≤ 2*a - b := by linarith
    nlinarith only [mul_le_mul_of_nonneg_left ht hpos,
      mul_le_mul_of_nonneg_right hc (sq_nonneg (a - b))]

#print axioms corrected

end CompilerCheck
