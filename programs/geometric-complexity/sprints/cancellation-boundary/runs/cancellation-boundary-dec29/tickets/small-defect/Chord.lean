import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResidualChord

/-- Determinant interpolation in the two price coordinates. -/
theorem projections (a b c d G i : ℝ) :
    a*(d*G-c*i) + c*(a*i-b*G) = G*(a*d-b*c) ∧
    b*(d*G-c*i) + d*(a*i-b*G) = i*(a*d-b*c) := by
  constructor <;> ring

/-- The short initial segment retains a nonzero pivot. -/
theorem pivot (a c B s : ℝ) (ha : 1 ≤ a) (hb : a ≤ B)
    (hc : -B ≤ c) (hs : 0 ≤ s) (hsmall : 4*B*s ≤ 1) :
    1/2 ≤ (1-s)*a + s*c := by
  nlinarith [mul_le_mul_of_nonneg_right hb hs, mul_le_mul_of_nonneg_right hc hs]

/-- The gap between any two ratios along the normalized chord. -/
theorem change (a b c d s : ℝ) :
    a*((1-s)*b+s*d)-b*((1-s)*a+s*c) = s*(a*d-b*c) := by
  ring

/-- Once a removed approximation is affine on a triple, the remaining
    defect at the triple cannot lie in [0,D] if the quadratic margin beats
    two errors per unit of half second difference. -/
theorem knot (s D e i : ℝ) (hm : D + 2*e < s)
    (a b c : ℝ) (ha : a ≤ D) (hb : 0 ≤ b) (hc : c ≤ D)
    (u v w : ℝ) (hu : 2*v ≤ u+w)
    (x y z : ℝ) (hx : x+z = 2*y)
    (l m r : ℝ)
    (hl : |l-x| ≤ e) (he : |m-y| ≤ e) (hr : |r-z| ≤ e)
    (left : a+l = s*(i-1)^2 + u)
    (mid : b+m = s*i^2 + v)
    (right : c+r = s*(i+1)^2 + w) : False := by
  linarith [(abs_le.mp hl).2,(abs_le.mp he).1,(abs_le.mp hr).2]

/-- The collision estimate in a Hamming ball. Here b is its size,
    t the number of columns and f the density threshold. -/
theorem collision (b t f sum sq : ℝ) (hb : 0 < b) (ht : 0 < t)
    (hf : 0 < f) (hsize : 2 ≤ b*f) (htotal : t*(b*f) ≤ sum)
    (hcauchy : sum^2 ≤ t*sq) :
    b^2*t*f^2 ≤ 2*(sq-sum) := by
  have sh : 2*t ≤ sum := by nlinarith [mul_le_mul_of_nonneg_left hsize ht.le]
  have sm : 0 ≤ sum := by linarith
  have bound : t*sum*2 ≤ sum^2 := by nlinarith [mul_le_mul_of_nonneg_right sh sm]
  have sqh := pow_le_pow_left₀ (show 0 ≤ t*(b*f) by positivity) htotal 2
  apply le_of_mul_le_mul_left _ ht
  linarith

#print axioms projections
#print axioms pivot
#print axioms change
#print axioms knot
#print axioms collision

end ResidualChord
