import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedSlack

/-- Raising the Hölder bound for h biased directions to the fourth
power, with x the measure of the retained orientations. -/
theorem marks (h x : ℝ) (hx : 0 < x)
    (holder : (h*x/4)^4 ≤ x^3 * (3*h^2)) :
    h^2*x ≤ 768 := by
  by_cases hz : h = 0
  · rw [hz]
    norm_num
  have a : 0 < h^2*x^3 := mul_pos (sq_pos_of_ne_zero hz) (pow_pos hx _)
  apply le_of_mul_le_mul_right _ a
  linarith only [holder]

/-- Fixed-prefix excess at the threshold 3/4: no sign restriction
on the centered cut statistic z. -/
theorem moments (w y z : ℝ) (hw : 0 < w) (hy : y ≤ 5*w/8 + z) :
    max (y - 3*w/4) 0 * (w/8) ≤ z^2 ∧
    max (y - 3*w/4) 0 * (w/8)^3 ≤ z^4 := by
  have hu : 0 < w/8 := by linarith
  rcases le_total (y - 3*w/4) 0 with hn | hp
  · rw [max_eq_right hn, zero_mul, zero_mul]
    exact ⟨sq_nonneg _, by linarith only [sq_nonneg (z^2)]⟩
  rw [max_eq_left hp]
  have hz : w/8 ≤ z := by linarith
  have hz0 : 0 ≤ z := hu.le.trans hz
  have hdiff : y - 3*w/4 ≤ z := by linarith
  constructor
  · simpa [pow_two] using mul_le_mul hdiff hz hu.le hz0
  · have a := mul_le_mul hdiff (pow_le_pow_left₀ hu.le hz 3)
      (pow_nonneg hu.le 3) hz0
    linarith only [a]

/-- Passing from one prefix to the end of its geometric mass interval. -/
theorem lastPrefix (w W y Y : ℝ) (h : W ≤ 6*w/5) (inc : y ≤ Y) :
    y - 9*w/10 ≤ max (Y - 3*W/4) 0 := by
  apply le_trans _ (le_max_left _ _)
  linarith

#print axioms marks
#print axioms moments
#print axioms lastPrefix

end PairedSlack
