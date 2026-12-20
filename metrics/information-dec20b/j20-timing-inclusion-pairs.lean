import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace MixedPairs

theorem empiricalVariance (t d x y : ℝ) (hd : d ≠ 0) :
    x^2 * (t*(1-t)*y*(1-y) + (t/d)^2*d*(1-d)*y*(1-y) +
    2*(t/d)*t*d*y*(1-y)) =
    x^2*y*(1-y)*(t+t^2/d) := by
  field_simp
  ring

theorem calibration (a v g s w : ℝ) (hw : w ≠ 0)
    (hs : s = (a - v - g)/w^2) :
    v + g + w^2*s = a := by
  rw [hs]
  field_simp

theorem mean (t y g : ℝ) (h : (1-t)*g = 1/2-t*y) :
    t*(1-y)+(1-t)*(1-g) = 1/2 := by linarith

theorem paidGap (k F r c u w b : ℝ) (hu : u = 3/5)
    (joint : c = r + k*(u-1/2)-F)
    (single : w = b - k/2 - F)
    (cert : b > r + k*(3/5) + 31/1000) :
    w > c + 31/1000 := by
  rw [hu] at joint
  linarith

#print axioms empiricalVariance
#print axioms calibration
#print axioms mean
#print axioms paidGap
end MixedPairs
