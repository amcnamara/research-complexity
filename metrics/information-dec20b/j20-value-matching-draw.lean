import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchingDraw

theorem alignment (m h : ℝ) (small : h ≤ m/8) :
    11*m/16 - h - (m-h)/2 ≥ m/8 := by linarith

theorem firstHits (m h c : ℝ) (pos : 0 ≤ m)
    (many : m/8 ≤ h) (a : 7*m/8 ≤ c) :
    3 * (m^3/128) ≤ h*c^2/4 := by
  have s : 49*m^2/64 ≤ c^2 := by nlinarith
  have p := mul_le_mul_of_nonneg_left s (show 0 ≤ h by linarith)
  have q := mul_le_mul_of_nonneg_right many (sq_nonneg m)
  nlinarith [mul_nonneg pos (sq_nonneg m)]

theorem retry (d : ℝ) (small : d ≤ 1/64) :
    1/2 ≤ (2/3)*(1-d) := by linarith

theorem learner (e p : ℝ) (lo : 2/3 ≤ p)
    (err : e ≤ 1/8) : p*e + (1-p) ≤ 5/12 := by
  nlinarith

#print axioms alignment
#print axioms firstHits
#print axioms retry
#print axioms learner

end MatchingDraw
