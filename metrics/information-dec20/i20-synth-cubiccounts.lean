import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CubicCounts

/-- M bounds the shifted counts, P is their summed adjacent-slice penalty. -/
theorem outside (m M P t : ℝ) (hm : 0 ≤ m) (hp : 2 ≤ P)
    (large : M^2 ≤ 2*P) (prod : t ≤ m*M^2) :
    -10*m*P+t ≤ -16*m := by
  linarith [mul_le_mul_of_nonneg_left large hm, mul_le_mul_of_nonneg_left hp hm]

def score (m x y z : ℝ) := -10*m*(x*(x-1)+y*(y-1)+z*(z-1))+x*y*z

theorem mixed (m x y z : ℝ) :
    score m (x+1) (y+1) (z+1) - score m x (y+1) (z+1)
    - score m (x+1) y (z+1) - score m (x+1) (y+1) z
    + score m x y (z+1) + score m x (y+1) z + score m (x+1) y z
    - score m x y z = 1 := by
  unfold score
  ring

def poly (a b c d t : ℝ) := a*t^3+b*t^2+c*t+d

theorem excursion (a b c d h : ℝ) :
    poly a b c d (1+h) + poly a b c d (1-h) - 2*poly a b c d 1 =
    h^2 * (poly a b c d 2 - 2*poly a b c d 1 + poly a b c d 0) := by
  unfold poly
  ring

/-- A positive first-population curvature q forces negative
second-population curvature v with common headroom w. -/
theorem curvature (a b c d e r h q v w : ℝ)
    (plus : a ≤ e+w) (minus : b ≤ e+w) (other : d ≤ e+w)
    (first : a+b-2*c = h^2*q) (second : c+d-2*e = r^2*v) :
    r^2*v ≤ 2*w-h^2*q/2 := by linarith

#print axioms outside
#print axioms mixed
#print axioms excursion
#print axioms curvature
end CubicCounts
