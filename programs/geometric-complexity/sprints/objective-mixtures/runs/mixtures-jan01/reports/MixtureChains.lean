import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureChains

theorem suffix (s r u v : ℝ) :
    (s+u)*(r+v) = s*r + u*r + v*(s+u) := by ring

theorem minGap (x y a : ℝ) :
    min (x-a) (y-a) + a = min x y := by
  rcases le_total x y with h|h
  · rw [min_eq_left (sub_le_sub_right h a), min_eq_left h, sub_add_cancel]
  · rw [min_eq_right (sub_le_sub_right h a), min_eq_right h, sub_add_cancel]

theorem splitUp (t d x b : ℝ) :
    (t-d)*x+d*(x+b) = t*x+d*b := by ring

theorem splitDown (t d x b : ℝ) :
    (t+d)*x+(-d)*(x-b) = t*x+d*b := by ring

theorem window (t d : ℝ) (lo : -3*t ≤ 4*d) (hi : 4*d ≤ 3*t)
    (b : ℝ) (hb : b = 0 ∨ b = 1) :
    t ≤ 8*(d*b+(t-d)/2) ∧ 8*(d*b+(t-d)/2) ≤ 7*t := by
  rcases hb with h|h <;> rw [h] <;> constructor <;> linarith

theorem opposite (a x y : ℝ) (ha : 0 < a) :
    min (x-a) y < min x y ↔ x-a < y := by
  constructor
  · intro h
    by_contra hn
    rw [min_eq_right (le_of_not_gt hn)] at h
    exact (not_lt.mpr (min_le_right x y)) h
  · intro h
    rw [min_eq_left h.le]
    exact lt_min (by linarith) h

theorem twoSteps (a x y z : ℝ) (h : x-a < y) (l : z ≤ x) :
    z-a < y := by linarith

theorem large (w x : ℝ) (hw : 2 ≤ 3*w) (hx : w ≤ x) :
    min w (max 0 (2*(x-(1-w)))) = w :=
  min_eq_left (le_trans (by linarith : w ≤ 2*(x-(1-w))) (le_max_right _ _))

end MixtureChains
