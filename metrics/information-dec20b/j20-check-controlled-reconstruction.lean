import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PolicyCheck
open Finset

/-- At one vertex any nonnegative flow above all child demands
already pays their sum, for each action separately. -/
theorem flow {α : Type} [Fintype α] (q d : α → ℝ)
    (g p : ℝ) (hq : ∑ y, q y = p)
    (hd : ∀ y, d y ≤ g * q y) :
    ∑ y, d y ≤ g * p := by
  rw [← hq, mul_sum]
  exact sum_le_sum fun y _ => hd y

/-- Policy-event deficit using any common upper scale at least one. -/
theorem deficit (p q m g e η : ℝ) (hp : p ≤ 1)
    (he : p - m ≤ e) (hd : m ≤ g * q)
    (hg : 1 ≤ g) (hs : (1-η)*g ≤ 1+e) (he0 : 0 ≤ e) :
    p - q ≤ η + 2*e := by
  apply le_of_mul_le_mul_left _ (show 0 < g by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr hg) (sub_nonneg.mpr hp),
             mul_nonneg (sub_nonneg.mpr hg) he0]

/-- A signed-zero branch can still need twice the nonzero child's
absolute demand. The assigned weights concern one action. -/
theorem opposite (s a b g : ℝ) (ha : s ≤ g*a) (hb : s ≤ g*b) :
    2*s ≤ g*(a+b) := by linarith

#print axioms flow
#print axioms deficit
#print axioms opposite
end PolicyCheck
