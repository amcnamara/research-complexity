import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

/- Per-monomial transport in a pebble game. Scores include the bias.
   A and B are two nonempty completion fibers with parity prescribed.
   Each summand can use a different bijection. -/
namespace InvariantCuts
open Finset

variable {A B I : Type} [Fintype A] [Fintype B] [Fintype I]

theorem transportSum (x : I → A → ℝ) (y : I → B → ℝ)
    (e : I → A ≃ B) (matchTerm : ∀ i a, x i a = y i (e i a)) :
    (∑ a, ∑ i, x i a) = ∑ b, ∑ i, y i b := by
  rw [sum_comm, sum_comm (s := (univ : Finset B))]
  exact sum_congr rfl fun i _ => Fintype.sum_equiv (e i) (x i) (y i) (matchTerm i)

theorem constantSign [Nonempty A] (x : I → A → ℝ) (p : Prop)
    (flat : ∀ a, p ↔ 0 ≤ ∑ i, x i a) :
    p ↔ 0 ≤ ∑ a, ∑ i, x i a := by
  constructor
  · exact fun hp => sum_nonneg fun a _ => (flat a).mp hp
  · intro h
    by_contra hp
    have hneg : (∑ a, ∑ i, x i a) < ∑ _a : A, (0 : ℝ) :=
      sum_lt_sum_of_nonempty univ_nonempty fun a _ => lt_of_not_ge (mt (flat a).mpr hp)
    rw [sum_const_zero] at hneg
    exact (not_lt_of_ge h) hneg

theorem transportGate [Nonempty A] [Nonempty B] (x : I → A → ℝ) (y : I → B → ℝ)
    (p q : Prop) (flatX : ∀ a, p ↔ 0 ≤ ∑ i, x i a) (flatY : ∀ b, q ↔ 0 ≤ ∑ i, y i b)
    (e : I → A ≃ B) (matchTerm : ∀ i a, x i a = y i (e i a)) : p ↔ q := by
  rw [constantSign x p flatX, constantSign y q flatY, transportSum x y e matchTerm]

#print axioms transportSum
#print axioms transportGate

end InvariantCuts
