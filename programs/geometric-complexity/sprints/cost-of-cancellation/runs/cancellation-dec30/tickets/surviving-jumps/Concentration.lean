import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallConcentration

/-- One convex midpoint inequality on each side, with one affine half. -/
theorem extrapolate (left2 left1 x right1 right2 : ℝ)
    (hl : 2*left1 ≤ left2+x) (hr : 2*right1 ≤ right2+x)
    (h : 2*left1 = left2+x ∨ 2*right1 = right2+x) :
    max (2*left1-left2) (2*right1-right2) = x := by
  apply le_antisymm (max_le (by linarith) (by linarith))
  rcases h with h|h
  · exact le_max_of_le_left (by linarith)
  · exact le_max_of_le_right (by linarith)

/-- Each extrapolation cancels its dependence on the common radius. -/
theorem affine (x slope radius : ℝ) :
    2*(x+radius*slope) - (x+(2*radius)*slope) = x := by ring

def clip (b u : ℝ) : ℝ := max (-b) (min b u)

theorem mask (b u r M : ℝ) (hm : 0 ≤ M) (hu : |u| ≤ M*r)
    (hb : b = 0 ∨ r ≤ b) (hr : 0 < r) :
    clip (M*b) u = if b = 0 then 0 else u := by
  rcases hb with h|h
  · simp [h, clip]
  · have hn : b ≠ 0 := by linarith
    have hh := abs_le.mp (hu.trans (mul_le_mul_of_nonneg_left h hm))
    rw [if_neg hn, clip, min_eq_right hh.2, max_eq_right hh.1]

/-- The tangent probe uses only constant multiples of the two readings.
    A nonzero test contributes at least the promised separation times r. -/
theorem tangent (a b c d r eta : ℝ) (hr : 0 ≤ r)
    (h : eta ≤ |a*d-b*c|) :
    r*eta ≤ |(r*a)*d-(r*b)*c| := by
  rw [show r*a*d-r*b*c = r*(a*d-b*c) by ring, abs_mul, abs_of_nonneg hr]
  exact mul_le_mul_of_nonneg_left h hr

theorem reject (z eta r : ℝ) (he : 0 < eta) (hz : r*eta ≤ z) :
    max 0 (r-z/eta) = 0 := by
  exact max_eq_left (sub_nonpos.mpr ((le_div_iff₀ he).mpr hz))

#print axioms extrapolate
#print axioms affine
#print axioms mask
#print axioms tangent
#print axioms reject

end WallConcentration
