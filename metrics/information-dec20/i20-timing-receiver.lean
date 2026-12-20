import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReceiverGain
open Real

/-- Pair of opposite resolvent eigenvalues in the symmetrized Hessian. -/
theorem resolvent (a z : ℝ) (lo : -1 < z) (hi : z < 1) :
    2 * a^2 ≤ (a / (1+z))^2 + (a / (1-z))^2 := by
  have hp : 0 < 1+z := by linarith
  have hm : 0 < 1-z := by linarith
  have h : 0 ≤ 2*a^2*z^2*(3-z^2) := by
    have h1 := mul_pos hp hm
    have h2 : 0 ≤ 3-z^2 := by nlinarith
    exact mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) (sq_nonneg a))
      (sq_nonneg z)) h2
  field_simp
  rw [le_div_iff₀ (mul_pos (pow_pos hp 2) (pow_pos hm 2))]
  linarith only [h]

/-- A small-to-large eigenvalue ratio costs at least the log gap
    times the small eigenvalue in the entropy Hessian. -/
theorem pairCost (x y L : ℝ) (hy : 0 < y) (lt : y < x)
    (gap : L ≤ log (x/y)) :
    L*y ≤ x*y*((log x-log y)/(x-y)) := by
  have hx := hy.trans lt
  have h : 0 < x-y := sub_pos.mpr lt
  rw [log_div hx.ne' hy.ne'] at gap
  have h2 : 0 ≤ log x - log y := sub_nonneg.mpr (log_le_log hy lt.le)
  apply (mul_le_mul_of_nonneg_right gap hy.le).trans
  rw [← mul_div_assoc, le_div_iff₀ h]
  nlinarith only [mul_nonneg h2 (sq_nonneg y)]

/-- First-order gain from the two real Bell amplitudes and
    the small probability comparison used in the entropy expansion. -/
theorem rotation (c s t : ℝ) (norm : c^2+s^2 = 1)
    (gain : c^2-s^2+2*c*s = 1+2*t) :
    s^2 - t^2 = 2*c*s^3 := by
  have f : t = c*s-s^2 := by linarith
  rw [f]
  nlinarith only [congrArg (fun x : ℝ => x*s^2) norm]

#print axioms resolvent
#print axioms pairCost
#print axioms rotation
end ReceiverGain
