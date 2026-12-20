import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace JointLearning

theorem mass (c d : ℝ) (hc : c ≤ 1) (hd : d ≤ 1) :
    1-c*d ≤ 1-c+(1-d) := by nlinarith

theorem thin (p a c : ℝ) (hp : 0 ≤ p) (hc : 0 ≤ c) (hu : c ≤ 1)
    (lower : p*c ≤ a) : p*c^2 ≤ a := by
  nlinarith [mul_nonneg hp (sub_nonneg.mpr (show c^2 ≤ c by nlinarith))]

theorem fourth (x y bound : ℝ) (h : 0 ≤ x) (b : x ≤ bound)
    (hy : 0 ≤ y) : y*x^2 ≤ bound*(y*x) := by
  nlinarith [mul_le_mul_of_nonneg_left b (mul_nonneg hy h)]

theorem paired (original kernel loss a : ℝ) (o : original ≤ a)
    (k : kernel ≤ 2*a) (l : loss ≤ original+kernel) :
    loss ≤ 3*a := by linarith

#print axioms mass
#print axioms thin
#print axioms fourth
#print axioms paired
end JointLearning
