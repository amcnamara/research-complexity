import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace HiddenPayments

/-- One positive and one negative payment pay the residual at this box coordinate. -/
theorem boxIdentity (a p m : ℝ) :
    (1+a)*p+(1-a)*m = (p+m)+a*(p-m) := by ring

theorem boxSigns (a p m : ℝ) (ha : |a| ≤ 1) (hp : 0 ≤ p) (hm : 0 ≤ m) :
    0 ≤ (1+a)*p ∧ 0 ≤ (1-a)*m := by
  obtain ⟨lo,hi⟩ := abs_le.mp ha
  exact ⟨mul_nonneg (by linarith) hp, mul_nonneg (by linarith) hm⟩

/-- Integrating the dual multiplier against the prescribed observation cancels. -/
theorem dualSlack (loss support visible hidden offset cost extra : ℝ)
    (h : offset + extra = 0) :
    loss + support - (visible + hidden) + (cost + (hidden + extra)) =
      loss + support - (visible + offset - cost) := by linarith

/-- The two demand inequalities use the same discarded mass. -/
theorem room (total reserved : ℝ) (ht : 0 ≤ total) (hr : 32*reserved ≤ total) :
    17*reserved ≤ (total-reserved)-reserved := by linarith

/-- Normalize the displacement on an edge by the number of labels on one shore. -/
theorem shift (x y z : ℝ) (hx : |x| ≤ 1/16) (hy : |y| ≤ 1/16)
    (hz : |z| ≤ 1/16) : |x-y-z| ≤ 3/16 := by
  rw [abs_le] at *
  constructor <;> linarith

theorem rowMargin (n x s : ℝ) (hn : n ≠ 0) :
    n*(x/n) - (-s)/n - n*(s/n^2) = x := by field_simp; ring

theorem colMargin (n y s : ℝ) (hn : n ≠ 0) :
    s/n - n*(y/n) - n*(s/n^2) = -y := by field_simp; ring

/-- The harder example has an optimizer that cannot be affine on three prices. -/
theorem nonlinear (f : ℝ → ℝ) (hf : f 0 = (f (-1) + f 1)/2)
    (l : f (-1) = 1/2) (r : f 1 = 1) (o : f 0 = 0) : False := by linarith

#print axioms boxIdentity
#print axioms boxSigns
#print axioms dualSlack
#print axioms room
#print axioms shift
#print axioms rowMargin
#print axioms colMargin
#print axioms nonlinear
end HiddenPayments
