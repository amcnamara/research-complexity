import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LateCheck

/-- Both reverse relative entropies share the same path weights. -/
theorem pairCost (x : ℝ) (h : |x| ≤ 27/32) :
    -(Real.log (1+x) + Real.log (1-x)) / 2 ≤ 2*x^2 := by
  obtain ⟨hl, hu⟩ := abs_le.mp h
  have hp : 0 < 1+x := by linarith
  have hm : 0 < 1-x := by linarith
  have hb : 1/4 ≤ 1-x^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hl)]
  have hd : 0 < 1-x^2 := by linarith
  rw [← Real.log_mul hp.ne' hm.ne', show (1+x)*(1-x) = 1-x^2 by ring,
      ← Real.log_inv]
  have hi : (1-x^2)⁻¹ ≤ 1 + 4*x^2 := by
    rw [inv_le_iff_one_le_mul₀ hd]
    nlinarith [mul_le_mul_of_nonneg_right hb (sq_nonneg x)]
  linarith [Real.log_le_sub_one_of_pos (inv_pos.mpr hd)]

/-- Compare the two signed testing probabilities to a common baseline. -/
theorem testing (p q u d e : ℝ) (hp : 2/3 ≤ p) (hq : q ≤ 1/3)
    (hd : 2*(p-u)^2 ≤ d) (he : 2*(q-u)^2 ≤ e) :
    1/18 ≤ (d+e)/2 := by
  have hg : 1/3 ≤ p-q := by linarith
  nlinarith [sq_nonneg (p+q-2*u), sq_nonneg (p-q-1/3)]

end LateCheck

#print axioms LateCheck.pairCost
#print axioms LateCheck.testing
