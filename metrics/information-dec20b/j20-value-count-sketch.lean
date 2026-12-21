import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace CountSketch

theorem localSum (p q : ℝ) (h : p^2+q^2 = 4) :
    ((3*p+q)/8)^2 ≤ 10/16 := by
  nlinarith [sq_nonneg (p-3*q)]

theorem damp : (10/16 : ℝ)^2 < 1/2 := by norm_num

theorem margin : (10/16 : ℝ)^2 * 2 = 25/32 := by norm_num

#print axioms localSum
#print axioms damp
#print axioms margin

end CountSketch
