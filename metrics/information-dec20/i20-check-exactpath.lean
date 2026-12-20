import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ExactPathReview

/-- Conditional loss increment, valid even at a missing true letter. -/
theorem increment (c b d : ℝ) (hc : 0 < c) (hd : 0 ≤ d) (hb : b ≤ c) :
    d * Real.log (c / d) + d * b / c - b ≤ c - b := by
  rcases hd.eq_or_lt with h | h
  · subst d
    simp
    linarith
  have a := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos hc h)) h.le
  have step : d * (c/d - 1) = c - d := by field_simp
  rw [step] at a
  have tail : d*b/c ≤ d := (div_le_iff₀ hc).mpr (mul_le_mul_of_nonneg_left hb h.le)
  linarith

/-- Squared operator norm of the spectral multiplier in the trace bound. -/
theorem filter (x : ℝ) (hx : 0 ≤ x) : x / (1+x)^2 ≤ 1/4 := by
  have hp : 0 < 1+x := by linarith
  rw [div_le_div_iff₀ (pow_pos hp 2) (by norm_num : (0:ℝ) < 4)]
  nlinarith [sq_nonneg (x-1)]

/-- Sherman-Morrison potential gain after bounded perturbation.
w is the old quadratic form of the stored feature against the inverse. -/
theorem gain (x e w d : ℝ) (he : 0 ≤ e) (hed : e ≤ d) (hd : d ≤ 1)
    (h : 4*d ≤ (x+e)^2) (hw : 0 ≤ w) (hw1 : w ≤ 1) :
    d/2 ≤ x^2/(1+w) := by
  have h1 : d ≤ x^2 := by nlinarith [sq_nonneg (x-e)]
  rw [le_div_iff₀ (by linarith : 0 < 1+w)]
  nlinarith

#print axioms increment
#print axioms filter
#print axioms gain
end ExactPathReview
