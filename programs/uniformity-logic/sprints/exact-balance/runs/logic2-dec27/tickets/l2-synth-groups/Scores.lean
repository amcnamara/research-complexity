import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- One local test. d is the retained weight times the source fraction.
All measured quantities deviate by at most e, and the calibrated high
membership bound may itself lose e. -/
namespace GroupScores

noncomputable def yesScore (w d : ℝ) : ℝ := max (d - w / 3) 0
noncomputable def noScore (c t w d : ℝ) : ℝ := max (2*w/3 - d) 0 + max (c - w - t) 0

theorem lowFalse (w d W D e : ℝ) (low : d ≤ w/3) (h : 0 ≤ e)
    (hw : w-e ≤ W) (hd : D ≤ d+e) :
    yesScore W D ≤ 2*e := by
  unfold yesScore
  apply max_le <;> linarith

theorem highFalse (w d t c W D T e : ℝ) (high : 2*w/3 ≤ d)
    (cover : c ≤ w+t+e) (h : 0 ≤ e)
    (hw : w-e ≤ W) (hw' : W ≤ w+e) (hd : d-e ≤ D) (ht : t-e ≤ T) :
    noScore c T W D ≤ 5*e := by
  have a : max (2*W/3-D) 0 ≤ 2*e := by apply max_le <;> linarith
  have b : max (c-W-T) 0 ≤ 3*e := by apply max_le <;> linarith
  unfold noScore
  linarith

theorem highTrue (w d t c W D e gap : ℝ) (high : 2*w/3 ≤ d)
    (cover : c ≤ w+t+e) (slack : t+gap ≤ c) (h : 0 ≤ e)
    (hw : W ≤ w+e) (hd : d-e ≤ D) :
    gap/3 - 2*e ≤ yesScore W D := by
  unfold yesScore
  apply le_trans _ (le_max_left _ _)
  linarith

theorem lowTrue (w d t c W D T e gap : ℝ) (low : d ≤ w/3)
    (slack : t+gap ≤ c) (h : 0 ≤ e)
    (hw : w-e ≤ W) (hd : D ≤ d+e) (ht : T ≤ t+e) :
    gap/3 - 2*e ≤ noScore c T W D := by
  unfold noScore
  linarith [le_max_left (2*W/3-D) (0 : ℝ), le_max_left (c-W-T) (0 : ℝ),
    le_max_right (c-W-T) (0 : ℝ)]

theorem pairLower (p q z u v e : ℝ) (cal : 1/2-e ≤ q)
    (marg : p-e ≤ z) (joint : q+z ≤ u+1) (retained : u ≤ v) :
    p-1/2-2*e ≤ v := by linarith

#print axioms lowFalse
#print axioms highFalse
#print axioms highTrue
#print axioms lowTrue
#print axioms pairLower
end GroupScores
