import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DampedScore
open Real

noncomputable def adjust (c x : ℝ) := x - |x-c| / 128

/-- Clipping the score before damping cannot increase the weight. -/
theorem monotone (c : ℝ) : Monotone (adjust c) := by
  intro x y h
  have a := abs_sub_le y x c
  rw [abs_of_nonneg (sub_nonneg.mpr h)] at a
  unfold adjust
  linarith

/-- Relative changes of the correction across an entire conditional row. -/
theorem oscillation (c x y : ℝ) (range : |x-y| ≤ 2) :
    |(adjust c x - x) - (adjust c y - y)| ≤ 1/64 := by
  have a := abs_sub_le x y c
  have b := abs_sub_le y x c
  rw [abs_sub_comm y x] at b
  unfold adjust
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- After allowing the perturbation, both possible directions retain the
prescribed absolute gap. Use base odds or reciprocal odds as appropriate. -/
theorem slack (ratio loss : ℝ) (h : 1089/625 ≤ ratio) (l : loss ≤ 1/16) :
    log (25/16) ≤ log ratio - loss := by
  have hr : 0 < ratio := by linarith
  have pos : 0 < (25/16 : ℝ) := by norm_num
  have k : (25/16)/ratio ≤ 15/16 := by
    rw [div_le_iff₀ hr]
    linarith
  have j := log_le_sub_one_of_pos (div_pos pos hr)
  rw [log_div pos.ne' hr.ne'] at j
  linarith

theorem minimum (u x : ℝ) (hu : 3/64 ≤ u) (hx : -(1/64) ≤ x) :
    1/28 ≤ u * exp x := by
  have h : 63/64 ≤ exp x := by linarith [add_one_le_exp x]
  nlinarith [mul_le_mul hu h (by norm_num : (0:ℝ) ≤ 63/64) (by linarith : 0 ≤ u)]

/-- The local penalty saves an exponential factor without changing the
mass of words exactly at the chosen value. -/
theorem tail (c x t : ℝ) (away : 512*t ≤ |x-c|) :
    exp (adjust c x) ≤ exp x * exp (-4*t) := by
  rw [← exp_add, exp_le_exp]
  unfold adjust
  linarith

#print axioms monotone
#print axioms oscillation
#print axioms slack
#print axioms minimum
#print axioms tail
end DampedScore
