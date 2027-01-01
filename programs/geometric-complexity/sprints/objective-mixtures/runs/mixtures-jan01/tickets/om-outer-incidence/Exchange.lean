import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectExchange

theorem secondDifference (common i j a c ij ac ic aj : ℝ) :
    (common+i+j+ij)+(common+a+c+ac)-(common+i+c+ic)-(common+a+j+aj) =
       ij+ac-ic-aj := by ring

theorem quadratic (a b c : ℝ) (hz : c = 0) (ho : a+b+c = 0)
    (ht : 4*a+2*b+c = 0) : a = 0 ∧ b = 0 ∧ c = 0 := by
  constructor
  · linarith
  · constructor <;> linarith

theorem linear (a b : ℝ) (hz : 0 ≤ b) (ho : a+b = 0)
    (ht : 0 ≤ 2*a+b) : a = 0 ∧ b = 0 := by constructor <;> linarith

theorem triple (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (h : x+y+z = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  constructor
  · linarith
  · constructor <;> linarith

theorem interiorStep (x y z w η : ℝ) (hx : 0 < x) (hy : y = 0)
    (hz : z = 0) (hw : w = 0) (hη : 0 < η) :
    0 < η*(x+y-z-w) := by
  rw [hy, hz, hw, add_zero, sub_zero, sub_zero]
  exact mul_pos hη hx

#print axioms secondDifference
#print axioms quadratic
#print axioms linear
#print axioms triple
#print axioms interiorStep
end DirectExchange
