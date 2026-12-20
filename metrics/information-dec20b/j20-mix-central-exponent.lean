import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CentralExponent

theorem childBudget (joint left right inf px py ju jv : ℝ)
    (dec : joint = left + right + inf)
    (hl : 0 ≤ left) (hr : 0 ≤ right) (hx : 0 ≤ px) (hy : 0 ≤ py)
    (hu : ju ≤ inf) (hv : jv ≤ inf) :
    (left - px + ju) + (right - py + jv) ≤ 2 * joint := by
  linarith

theorem exactThreshold (b c : ℝ) (hc : c ≥ 0)
    (step : c^2 = 4 + 2*b)
    (r : ℝ) (hr : r ≥ 3) (root : r^2 = 4 + 2*r) (h : b ≥ r) :
    r ≤ c ∧ 3*(c-r) ≤ b-r := by
  have hp : r ≤ c := by
    by_contra! hn
    nlinarith [mul_pos (sub_pos.mpr hn) (show 0 < r+c by linarith)]
  constructor
  · exact hp
  · nlinarith [mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ c+r-6 by linarith)]

theorem crossedDifference (u v a b : ℝ) :
    u*v - a*v - u*b + a*b = (u-a)*(v-b) := by ring

theorem thinningBase :
    (2:ℚ)^33 * (5/27)^15 * (6/5)^10 < (961/1000)^15 := by norm_num

#print axioms childBudget
#print axioms exactThreshold
#print axioms crossedDifference
#print axioms thinningBase
end CentralExponent
