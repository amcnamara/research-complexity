import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace CountCheck

/-- Expected weighted square at one coefficient on adding a centered
two-point increment times the shift difference. -/
theorem innovation (p a b x y : ℝ) (h : p*a+(1-p)*b=0) :
    p*(x+a*y)^2+(1-p)*(x+b*y)^2 = x^2+(p*a^2+(1-p)*b^2)*y^2 := by
  linear_combination 2*x*y*h

/-- Sum with weights 4^|k|. A shift costs at most four in squared norm. -/
theorem difference (x y : ℝ) :
    (x-y)^2 ≤ 3*x^2 + 3/2*y^2 := by
  nlinarith only [sq_nonneg (2*x+y)]

/-- b bounds expected squared weighted norm. v is cumulative residual
variance already spent, w the new charge. -/
theorem step (b v w : ℝ) (hb : 0 ≤ b) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : (1-9*v)*b ≤ 1) :
    (1-9*(v+w))*((1+9*w)*b) ≤ 1 := by
  have h' := mul_nonneg (mul_nonneg (add_nonneg hv hw) hw) hb
  nlinarith only [h, h']

theorem finish (b v : ℝ) (hb : 0 ≤ b) (hv : v ≤ 1/1048576)
    (h : (1-9*v)*b ≤ 1) :
    5/3*(b-1) ≤ (1/128)^2 := by
  nlinarith only [h, mul_le_mul_of_nonneg_right hv hb]

#print axioms innovation
#print axioms difference
#print axioms step
#print axioms finish
end CountCheck
