import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RigidDirect

/-- Independent success mass three pays the least expensive choice in full. -/
theorem pay {E : Type*} [Fintype E] (w cost : E → ℝ) (u : ℝ)
    (hu : 0 ≤ u) (h : 3 ≤ ∑ e, w e)
    (hc : ∀ e, w e * u ≤ 3 * cost e) : u ≤ ∑ e, cost e := by
  have ha := Finset.sum_le_sum (s := Finset.univ) (fun e _ => hc e)
  rw [← Finset.sum_mul, ← Finset.mul_sum] at ha
  linarith [mul_le_mul_of_nonneg_right h hu]

/-- Each price order uses one fixed swap and one fixed mass increment. -/
theorem change (A B C D u : ℝ) :
    u * ((A-B)-(C-D)) = (u*A-u*B)-(u*C-u*D) := by ring

/-- The swap changes the singleton vector by a fixed amount, independent
    of the column. On a filler edge it changes the pair by the other bit. -/
theorem swap (f a b c : ℝ) (hf : f = 1) (ha : a = 0) :
    (f+b-(a+b))-(f+c-(a+c)) = 0 ∧
    (f*b-a*b)-(f*c-a*c) = b-c := by
  rw [hf, ha]
  constructor <;> ring

/-- A price comparison after averaging remains strict even when all
    calibrated readings used in it are merely nonnegative. -/
theorem strict (base high low err reduction measured paid : ℝ)
    (hb : base < 0) (hd : err ≤ reduction) (hp : measured ≤ paid)
    (hr : 0 ≤ base + (high - low) + err - reduction + (measured-paid)) :
    low < high := by linarith

#print axioms pay
#print axioms change
#print axioms swap
#print axioms strict

end RigidDirect
