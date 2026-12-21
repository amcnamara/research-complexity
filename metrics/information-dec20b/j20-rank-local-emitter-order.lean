import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace LocalEmitterOrder

/-- Average over four independent endpoint basis pairs, one of which exposes the copy. -/
theorem edge (x : ℝ) : (3*x + x/2)/4 = x*(7/8) := by
  ring

/-- Three modes, four mode-setting pairs, then four endpoint pairs. -/
theorem crossing (x : ℝ) :
    (11*x + (3*x + x/2)/4)/12 = x*(95/96) := by
  ring

/-- Recovering two mode flags and the two selected slots only. -/
theorem pair (m l r : ℝ) (hm : 1 ≤ m) (hl : 3*m ≤ l) (hr : 3*m ≤ r) :
    1/192 ≤ (l*r) / (3*(8*m*(8*m-1)/2)*4*4) := by
  have h : 0 < 3*(8*m*(8*m-1)/2)*4*4 := by
    nlinarith [mul_pos (show 0 < 8*m by linarith) (show 0 < 8*m-1 by linarith)]
  apply (le_div_iff₀ h).2
  nlinarith [mul_le_mul hl hr (show 0 ≤ 3*m by linarith) (show 0 ≤ l by linarith)]

/-- Conditional good probability p, squared TV gap t, future average x. -/
theorem step (x t p : ℝ) (hx : 0 ≤ x) (ht : 0 ≤ t) (hp : 1/192 ≤ p) :
    (1-p)*x + p*((1-t)*x) ≤ (1-t/192)*x := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (mul_nonneg ht hx)]

/-- The matching decay beats the paid dimension even with just one edge per copy. -/
theorem decay : 2 * (95/96 : ℚ)^128 < 1 := by
  norm_num

#print axioms edge
#print axioms crossing
#print axioms pair
#print axioms step
#print axioms decay
end LocalEmitterOrder
