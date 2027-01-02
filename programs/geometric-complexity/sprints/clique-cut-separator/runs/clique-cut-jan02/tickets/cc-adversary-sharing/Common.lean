import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Common

/-- Substituting the borrow from the weighted prefixes. -/
theorem prefixStep (L D p q a c : ℝ) (h : D = L*c) :
    D + L*(a-p+q) = (2*L)*((a-p+q+c)/2) := by rw [h]; ring

/-- Local positivity when either an input digit or the borrow differs. -/
theorem charge (B j d c u v : ℝ) (hj : 0 ≤ j) (hB : 1 ≤ B-j-1)
    (hd : 0 ≤ d) (h : 1 ≤ d+c) (hu : u ≤ 1) (hv : v ≤ 1) :
    0 ≤ B*d + (B-j)*c - u - (B-j-1)*v := by
  linarith [mul_nonneg hj hd, mul_nonneg (show 0 ≤ B-j by linarith)
      (show 0 ≤ d+c-1 by linarith),
    mul_nonneg (show 0 ≤ B-j-1 by linarith) (show 0 ≤ 1-v by linarith)]

/-- At the matching input triple nonnegativity forces both outputs. -/
theorem force (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 1 ≤ w)
    (h : 0 ≤ -u-w*v) : u = 0 ∧ v = 0 := by
  have h' := mul_nonneg (show 0 ≤ w-1 by linarith) hv
  constructor <;> linarith

/-- One step of the telescope, with an arbitrary fractional input. -/
theorem advance (B j H D c v d u : ℝ) :
    (B*H-D-(B-j)*c) + (B*d+(B-j)*c-u-(B-j-1)*v) =
      B*(H+d)-(D+u)-(B-(j+1))*v := by ring

theorem guard (e b : ℝ) (he : e ≤ 1) (hb : 1 ≤ b) :
    0 ≤ b-e := by linarith

#print axioms prefixStep
#print axioms charge
#print axioms force
#print axioms advance
#print axioms guard
end Common
