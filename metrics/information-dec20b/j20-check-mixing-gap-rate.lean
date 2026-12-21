import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace GapReview

theorem residual (v z b c u x r s : ℝ) (h : z-b=s*c*r) :
    c*u*x+v*z-v*b = s*c*(v*r)+c*u*x := by
  linear_combination v * h

theorem innovation (x z a b h u : ℝ) :
    ((x+h*u*z)-(a+h*u*b))^2 =
      (x-a)^2 + 2*(x-a)*h*u*(z-b) + h^2*u^2*(z-b)^2 := by ring

theorem coupling (x z r h u v k : ℝ) :
    (x+h*u*z)*(v*r+k*u*x) =
      v*(x*r) + k*u*x^2 + h*v*u*z*r + h*k*u^2*z*x := by ring

theorem defective (a b c q : ℝ) (hb : b ≠ 0) (hq : 0 < q) :
    let v := fun i : ℝ => a + (c+b*i)
    q^2*(v 0*v 2-v 1^2) < 0 := by
  dsimp
  have hp : 0 < q^2*b^2 := mul_pos (sq_pos_of_pos hq) (sq_pos_of_ne_zero hb)
  nlinarith

#print axioms residual
#print axioms innovation
#print axioms coupling
#print axioms defective
end GapReview
