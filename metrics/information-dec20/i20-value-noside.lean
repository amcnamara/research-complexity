import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ValueNoSide

/-- P is the chance of a strict backwards crossing, Q is the
    chance of a forwards one multiplied by the reciprocal class count. -/
theorem score (H h P Q g : ℝ)
    (h0 : 0 ≤ h) (h1 : h ≤ 1/10) (non : 0 ≤ H) (H1 : H ≤ 1/10)
    (hp : 0 ≤ P) (hq : 0 ≤ Q) (unit : P+Q ≤ 1)
    (hg : 0 ≤ g)
    (paid : H-h ≤ h*(2*g + P/3 - Q/5)) :
    2*H-H^2-2*H*(1-H)*P ≤
      2*h-h^2 + 4*h*g - h*(P+Q)/5 := by
  by_cases high : h/2 ≤ H
  · have hit : 9/10*h ≤ 2*H*(1-H) := by
      nlinarith only [high, mul_nonneg (show 0 ≤ H by linarith)
        (sub_nonneg.mpr H1)]
    have bound := mul_le_mul_of_nonneg_left paid (show 0 ≤ 2*(1-h) by linarith)
    have smaller := mul_le_mul_of_nonneg_left hit hp
    have keep : h*Q/5 ≤ 2*(1-h)*h*Q/5 := by
      nlinarith only [mul_nonneg (show 0 ≤ 1-2*h by linarith) (mul_nonneg h0 hq)]
    nlinarith only [bound, smaller, keep, sq_nonneg (H-h), mul_nonneg h0 hp,
      mul_nonneg (sq_nonneg h) hp, mul_nonneg (sq_nonneg h) hg]
  · nlinarith only [high, sq_nonneg H, mul_nonneg h0 (sub_nonneg.mpr h1),
      mul_nonneg (mul_nonneg non (show 0 ≤ 1-H by linarith)) hp,
      mul_nonneg h0 (sub_nonneg.mpr unit), mul_nonneg h0 hg]

/-- If the selected mode is missing, even the matched mass
    outside the branch's mode is bounded by its mismatch. -/
theorem modal (a x : ℝ) (ha : 0 ≤ a) (hx : x ≤ 1/2) :
    a*x ≤ a*(1-x) := by
  apply mul_le_mul_of_nonneg_left _ ha
  linarith

#print axioms score
#print axioms modal
end ValueNoSide
