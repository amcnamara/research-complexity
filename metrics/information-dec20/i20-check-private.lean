import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Error bounds for affine interpolation of the quadratic terms in a binary cell. -/
namespace PrivateReview

theorem lineVariance (p x y : ℝ) :
    p*x^2 + (1-p)*y^2 - (p*x + (1-p)*y)^2 ≤ (y-x)^2/4 := by
  linarith only [sq_nonneg ((p-1/2)*(y-x))]

theorem triangleIdentity (a b c x y z : ℝ) (h : a+b+c=1) :
    a*x^2 + b*y^2 + c*z^2 - (a*x+b*y+c*z)^2 =
      a*b*(x-y)^2 + b*c*(y-z)^2 + c*a*(z-x)^2 := by
  have eq : c = 1-a-b := by linarith
  rw [eq]
  ring

theorem triangleVariance (a b c side : ℝ) (h : a+b+c=1) :
    (a*b+b*c+c*a)*(2*side^2) ≤ 2*side^2/3 := by
  have hh : a*b+b*c+c*a ≤ 1/3 := by
    linarith only [sq_nonneg (a-b), sq_nonneg (b-c), sq_nonneg (c-a),
      congrArg (fun x : ℝ => x^2) h]
  linarith only [mul_le_mul_of_nonneg_right hh (sq_nonneg side)]

theorem gap (v u bound s t : ℝ) (hv : 0 ≤ v) (hv' : v ≤ s)
    (hu : 0 ≤ u) (hu' : u ≤ t) (a b : ℝ)
    (h : 2 * max (-a) 0 * s + max (-b) 0 * t ≤ bound) :
    -(2*a*v+b*u) ≤ bound := by
  have h₁ := mul_le_mul_of_nonneg_right (le_max_left (-a) 0) hv
  have h₂ := mul_le_mul_of_nonneg_right (le_max_left (-b) 0) hu
  have h₃ := mul_le_mul_of_nonneg_left hv' (le_max_right (-a) 0)
  have h₄ := mul_le_mul_of_nonneg_left hu' (le_max_right (-b) 0)
  linarith only [h₁, h₂, h₃, h₄, h]

#print axioms PrivateReview.lineVariance
#print axioms PrivateReview.triangleIdentity
#print axioms PrivateReview.triangleVariance
#print axioms PrivateReview.gap
end PrivateReview
