import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RotationCheck

/-- Left multiplication by one discounted conditional characteristic
    factor preserves the uniform bound on the difference of products. -/
theorem step (x y u v : ℂ) (C : ℝ) (h : ‖u-v‖ ≤ C) (hv : ‖v‖ ≤ 1)
    (hxy : ‖x-y‖ ≤ C*(1-‖x‖)) : ‖x*u - y*v‖ ≤ C := by
  rw [show x*u - y*v = x*(u-v) + (x-y)*v by ring]
  apply (norm_add_le _ _).trans
  rw [norm_mul, norm_mul]
  have a := mul_le_mul_of_nonneg_left h (norm_nonneg x)
  have b := mul_le_mul_of_nonneg_left hv (norm_nonneg (x-y))
  linarith

/-- A real-part loss bounds the modulus loss for one block. -/
theorem discount (x y : ℂ) (d r t C : ℝ)
    (hr : 0 < r) (ht : 0 ≤ t) (hc : C*r = 2*t)
    (h : ‖x‖^2 ≤ 1-r*d) (hxy : ‖x-y‖ ≤ t*d) :
    ‖x-y‖ ≤ C*(1-‖x‖) := by
  apply hxy.trans
  apply le_of_mul_le_mul_right _ hr
  have h1 : r*d ≤ 2*(1-‖x‖) := by linarith [sq_nonneg (1-‖x‖)]
  linarith [mul_le_mul_of_nonneg_left h1 ht, congrArg (fun s : ℝ => (1-‖x‖)*s) hc]

/-- The real terminal instrument has difference determined by a
    doubled angle. -/
theorem terminal (x y : ℝ) (h : x^2+y^2=1) :
    (3*x^2+y^2)/4 = (1+(x^2-y^2)/2)/2 := by linarith

#print axioms step
#print axioms discount
#print axioms terminal
end RotationCheck
