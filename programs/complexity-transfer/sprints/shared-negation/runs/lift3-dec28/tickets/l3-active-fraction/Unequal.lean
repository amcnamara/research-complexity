import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith

namespace ActiveBank
open Finset

theorem once (ax bx ay byy az bz : ℕ)
    (hit : bx < ax) (rise : ax ≤ ay) (closed : ay = byy)
    (held : byy ≤ bz) (bit : az ≤ 1) : ¬bz < az := by omega

theorem shadowPrice (P c w price veto : ℝ) (positive : 0 < P)
    (charge : price ≤ c) (tail : P*w = P*price+veto) : P*w-veto ≤ P*c := by
  linarith [mul_le_mul_of_nonneg_left charge positive.le]

/-- The matrix entry F i j is G*u_i*w_i for j < i, and zero otherwise. -/
theorem unequalBill {I : Type} (s : Finset I) (P : ℝ)
    (intercept weight delta price : I → ℝ) (F : I → I → ℝ)
    (tangent : ∀ i ∈ s, weight i * intercept i =
        P*weight i * delta i - ∑ j ∈ s, F i j * delta j)
    (dual : ∀ j ∈ s, P*weight j = P*price j + ∑ i ∈ s, F i j) :
    ∑ i ∈ s, weight i * intercept i = P * ∑ i ∈ s, price i * delta i := by
  rw [sum_congr rfl tangent, sum_sub_distrib, sum_comm (f := fun i j => F i j * delta j)]
  rw [sub_eq_iff_eq_add, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  rw [dual i hi, add_mul, sum_mul, mul_assoc]

#print axioms once
#print axioms shadowPrice
#print axioms unequalBill
end ActiveBank
