import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Scalar parts of panel-gain.md. Distances use the full expanded coordinate
space before fixing a suffix. These facts do not assume a majority of maps. -/
namespace PanelGain

theorem gateChoice (a b : ℝ) (hs : 15/16 ≤ a+b) :
    29/24 ≤ 2*a ∨ 29/24 ≤ 2*b ∨ 29/24 ≤ 6*a*b := by
  by_cases ha : a ≤ 1/3
  · exact Or.inr (Or.inl (by linarith))
  by_cases hb : b ≤ 1/3
  · exact Or.inl (by linarith)
  right
  right
  have hp := mul_nonneg (sub_nonneg.mpr (le_of_not_ge ha))
    (sub_nonneg.mpr (le_of_not_ge hb))
  linarith

theorem gain (a b p d : ℝ) (hs : a+b+p=1)
    (lo : 1/(2:ℝ)^32 ≤ p) (hi : p ≤ 1/16)
    (orGate : 2*a*p ≤ d + 9/(2:ℝ)^44)
    (andGate : 2*b*p ≤ d + 9/(2:ℝ)^44)
    (majGate : 6*a*b*p ≤ d + 9/(2:ℝ)^44) :
    9/8 * p ≤ d := by
  have hp : 0 ≤ p := by linarith
  rcases gateChoice a b (by linarith) with h|h|h
  · linarith [mul_le_mul_of_nonneg_right h hp]
  · linarith [mul_le_mul_of_nonneg_right h hp]
  · linarith [mul_le_mul_of_nonneg_right h hp]

theorem steps : (1:ℝ)/16 < (9/8:ℝ)^200 / 2^32 := by norm_num

theorem decode (e dirt dist : ℝ) (he : e ≤ 1/128) (hd : dirt < 1/64)
    (triangle : dist ≤ (2*e+dirt)+(2*e+dirt)) :
    dist < 1/16 := by linarith

#print axioms gateChoice
#print axioms gain
#print axioms steps
#print axioms decode
end PanelGain
