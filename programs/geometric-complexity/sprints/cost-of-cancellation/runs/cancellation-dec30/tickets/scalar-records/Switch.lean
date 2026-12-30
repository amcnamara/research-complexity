import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Two distinct output walls switch at one physical comparison.
The first comparison is hidden when A is strictly maximal. -/
namespace TriangleSwitch

def middle (a b c : ℝ) : ℝ := max 0 (min (2 * (a - b)) (a - c))

theorem readout (a b c : ℝ) :
    max (b + middle a b c / 2) (c + middle a b c) = max a (max b c) := by
  unfold middle
  by_cases ha : a ≤ max b c
  · have h : min (2 * (a - b)) (a - c) ≤ 0 := by
      rcases le_max_iff.mp ha with h | h
      · exact (min_le_left _ _).trans (by linarith)
      · exact (min_le_right _ _).trans (by linarith)
    rw [max_eq_left h, max_eq_right ha]
    simp
  · have hb := (le_max_left b c).trans (le_of_not_ge ha)
    have hc := (le_max_right b c).trans (le_of_not_ge ha)
    have h : 0 ≤ min (2 * (a - b)) (a - c) := le_min (by linarith) (by linarith)
    rw [max_eq_right h, max_eq_left (le_of_not_ge ha)]
    rcases le_total (2 * (a - b)) (a - c) with h' | h'
    · rw [min_eq_left h', max_eq_left (by linarith)]
      linarith
    · rw [min_eq_right h', max_eq_right (by linarith)]
      linarith

#print axioms readout
end TriangleSwitch
