import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ValueSlack

/-- Validity of an output naming both primary strings implies enough
    probability of both independent availability coins firing. -/
theorem both (p q x y : ℝ) (a : x ≤ p) (b : y ≤ q)
    (p0 : 0 ≤ p) (y0 : 0 ≤ y) : x*y ≤ p*q := by
  exact mul_le_mul a b y0 p0

/-- Thinning the weighted availability to recover the original cap. -/
theorem thin (L R a t h : ℝ) (hr : 0 ≤ R)
    (paid : (1-t)*L*a ≤ R+2) (scale : h = R/(R+2)*(1-t)) :
    L*(h*a) ≤ R := by
  rw [scale]
  have hpos : 0 < R+2 := by linarith
  calc
    _ = R/(R+2)*((1-t)*L*a) := by ring
    _ ≤ R/(R+2)*(R+2) := mul_le_mul_of_nonneg_left paid (div_nonneg hr hpos.le)
    _ = R := div_mul_cancel₀ R (ne_of_gt hpos)

theorem lower (R t : ℝ) (hr : 0 ≤ R) (ht : 0 ≤ t)
    (large : 2 ≤ t*R) : 1-2*t ≤ R/(R+2)*(1-t) := by
  have hp : 0 < R+2 := by linarith
  rw [div_mul_eq_mul_div, le_div_iff₀ hp]
  nlinarith

/-- The coarse-law transfer with two affected positions. -/
theorem budget (x p r q s b e t : ℝ) (seed : x ≤ e+t)
    (wrong : p ≤ x+2*t) (thin : r ≤ p+6*t)
    (classes : q ≤ r+4*t) (target : s ≤ q+2*t)
    (tail : b ≤ s+2*t) :
    b ≤ e+17*t := by linarith

#print axioms both
#print axioms thin
#print axioms lower
#print axioms budget
end ValueSlack
