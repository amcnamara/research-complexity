import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RobustReview

/-- One additional likelihood ratio. The term a is a product
of earlier ratios, hence nonnegative with expectation one. -/
theorem ratio (a b : ℝ) (ha : 0 ≤ a) :
    |a*b - 1| ≤ |a - 1| + a * |b - 1| := by
  calc
    _ = |(a - 1) + a * (b - 1)| := by ring_nf
    _ ≤ |a - 1| + |a * (b - 1)| := abs_add_le _ _
    _ = _ := by rw [abs_mul, abs_of_nonneg ha]

/-- Off-sample loss cannot exceed full training loss plus two
tolerances on the simultaneous event. All losses are summed. -/
theorem withheld (m w u p s a : ℝ)
    (hw : 0 ≤ w) (hu : 0 ≤ u)
    (hcap : w ≤ m*u) (hpop : p ≤ 1)
    (hrest : (m-w)*(p-u) ≤ s) (hall : s ≤ a) :
    m*p ≤ a + 2*m*u := by
  linarith only [hrest, hall, hcap, mul_nonneg hw hu,
    mul_le_mul_of_nonneg_left hpop hw]

/-- The error on the actual generated continuation needs
one future charge even with a signed intermediate proxy.
On a maximizing event x is the training target, y the proxy mixture, z the label
mixture. The nonnegative prices include both proxy and future loss. -/
theorem actual (x y z g price err u c t : ℝ)
    (hx : |x-y| ≤ u+t) (hy : |y-z| ≤ err)
    (hz : |z-g| ≤ price) (hc : err+price ≤ u+c+t) :
    |x-g| ≤ 2*u+c+2*t := by
  have h₁ := abs_sub_le x y z
  have h₂ := abs_sub_le x z g
  linarith

#print axioms ratio
#print axioms withheld
#print axioms actual
end RobustReview
