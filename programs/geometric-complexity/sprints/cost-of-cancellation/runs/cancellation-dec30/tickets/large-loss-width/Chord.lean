import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LargeLoss

/-- A convex secant compared with an outer endpoint at distance a.
Reverse the segment to bound the other sign. -/
theorem middle (x y t a d W : ℝ) (secant : a * (y-x) ≤ d * (t-x))
    (far : 1/4 ≤ a) (nonneg : 0 ≤ x) (upper : t ≤ 2*W)
    (hd : 0 ≤ d) (hw : 0 ≤ W) : y-x ≤ 8*W*d := by
  by_cases h : 0 ≤ y-x
  · have h1 := mul_le_mul_of_nonneg_right far h
    have h2 := mul_le_mul_of_nonneg_left (show t-x ≤ 2*W by
      linarith only [upper, nonneg]) hd
    linarith only [h1, secant, h2]
  · linarith only [h, mul_nonneg hw hd]

/-- c can be arbitrarily small but must be positive. -/
theorem rescale (c s θ d z X W : ℝ) (hc : 0 < c) (hs : θ ≤ s)
    (ht : 0 < θ) (hz : 0 ≤ z) (hw : 0 ≤ W)
    (parameter : 2*s*d = c*z) (secant : c*X ≤ 8*W*d) :
    θ*X ≤ 4*W*z := by
  by_cases h : 0 ≤ X
  · have h1 := mul_le_mul_of_nonneg_right hs h
    have h2 := mul_le_mul_of_nonneg_left secant (show 0 ≤ s by
      linarith only [ht, hs])
    have h3 : c*(s*X) ≤ c*(4*W*z) := by
      linarith only [h2, congrArg (fun x : ℝ => W*x) parameter]
    exact h1.trans (le_of_mul_le_mul_left h3 hc)
  · linarith only [mul_nonpos_of_nonneg_of_nonpos ht.le (le_of_not_ge h),
      mul_nonneg hw hz]

def jump (x y z : ℝ) := x + z - 2*y

/-- Approximating the norm from inside only loses the two endpoint errors. -/
theorem mesh (x y z p q r J : ℝ)
    (curvature : J/4 ≤ jump x y z)
    (a : x - J/32 ≤ p) (b : q ≤ y) (c : z - J/32 ≤ r)
    (hj : 0 ≤ J) : J/8 ≤ jump p q r := by
  unfold jump at *
  linarith only [curvature, a, b, c, hj]

/-- D is the selected subinterval length. K is its support jump,
F the residual jump after the correction is affine on the subinterval. -/
theorem noFlatPiece (D κ θ S W K F : ℝ) (hd : 0 < D) (hw : 0 < W)
    (ht : 0 < θ) (hs : 0 ≤ S)
    (scale : S*θ*κ*D = 64*W)
    (lower : κ*D^2/8 ≤ K) (addition : S*K ≤ F)
    (upper : θ*F ≤ 4*W*D) : False := by
  have h := mul_le_mul_of_nonneg_left
    ((mul_le_mul_of_nonneg_left lower hs).trans addition) ht.le
  linarith only [h, upper, congrArg (fun x : ℝ => x*D) scale, mul_pos hw hd]

#print axioms middle
#print axioms rescale
#print axioms mesh
#print axioms noFlatPiece

end LargeLoss
