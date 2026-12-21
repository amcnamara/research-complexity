import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LogSpectrum
open Real

/-- Uniform bound for the singular increment in the log test after mass weighting. -/
theorem weightedLog (x y : ℝ) (hx : 0 < x) (h : x ≤ y) :
    x^2*(log y - log x) ≤ x*(y-x) := by
  have hy := hx.trans_le h
  have ht := log_le_sub_one_of_pos (div_pos hy hx)
  rw [log_div hy.ne' hx.ne'] at ht
  calc
    _ ≤ x^2*(y/x-1) := mul_le_mul_of_nonneg_left ht (sq_nonneg _)
    _ = x*(y-x) := by
      rw [sq, mul_sub, mul_assoc x x (y/x), mul_div_cancel₀ _ hx.ne']
      ring

/-- Transfer a normalized 1-Lipschitz later test through mass weighting. -/
theorem pulled (x y : ℝ) (hx : 0 < x) (h : x ≤ y)
    (f : ℝ → ℝ) (h0 : f 0 = 0)
    (hf : ∀ a b, |f a-f b| ≤ |a-b|) :
    |x^2*f (-2*log x)-y^2*f (-2*log y)| ≤
      (2*x + 2*(x+y)*|log y|)*(y-x) := by
  have hy := hx.trans_le h
  have hl := log_le_log hx h
  have hs : |f (-2*log x)-f (-2*log y)| ≤ 2*(log y-log x) := by
    apply (hf _ _).trans
    rw [abs_of_nonneg (by linarith : 0 ≤ -2*log x - -2*log y)]
    linarith
  have hz : |f (-2*log y)| ≤ 2*|log y| := by
    have := hf (-2*log y) 0
    rw [h0, sub_zero, sub_zero, abs_mul, abs_neg, abs_of_pos (by norm_num : (0:ℝ)<2)] at this
    exact this
  let u := f (-2*log x)
  let v := f (-2*log y)
  calc
    _ = |x^2*(u-v) - (y^2-x^2)*v| := by dsimp [u, v]; congr 1; ring
    _ ≤ |x^2*(u-v)| + |(y^2-x^2)*v| := abs_sub _ _
    _ ≤ x^2*(2*(log y-log x)) + (y^2-x^2)*(2*|log y|) := by
      have hp : 0 ≤ y^2-x^2 := by nlinarith
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg x), abs_of_nonneg hp]
      exact add_le_add (mul_le_mul_of_nonneg_left hs (sq_nonneg x))
        (mul_le_mul_of_nonneg_left hz hp)
    _ ≤ _ := by linarith [weightedLog x y hx h]

#print axioms weightedLog
#print axioms pulled
end LogSpectrum
