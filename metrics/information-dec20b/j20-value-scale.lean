import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScaleGap

/-- Score of the seven fixed tests and one adaptive test at a
budget of 603/1000 in normalized units. -/
theorem cap (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (h : x + y/20 ≤ 603/1000) :
    8*x^2 + (1-x)*y ≤ 291/100 := by
  let c : ℝ := 603/1000 - y/20
  have hc : x ≤ c := by unfold c; linarith
  have ht : 0 ≤ 8*c+8*x-y := by unfold c; linarith
  have hu := mul_nonneg (sub_nonneg.mpr hc) ht
  have hv := mul_nonneg hy (sub_nonneg.mpr hy')
  unfold c at hu
  nlinarith

/-- Two overlap demands after the full-support perturbation. -/
theorem demand (s a : ℝ)
    (hs : (4/5)^2 - 7/25 - 2/10000 ≤ s)
    (ha : (4/5)^2 + 1/5*1/5 - 7/25 - 2/10000 ≤ a) :
    291/100 < 7*s + a := by linarith

theorem gap (r f L : ℝ)
    (hr : (240:ℝ)/241*(603/1000)*L - 1 < r)
    (hf : f ≤ 3/5*L + 1) :
    3*L/6025 - 2 < r-f := by linarith

#print axioms cap
#print axioms demand
#print axioms gap
end ScaleGap
