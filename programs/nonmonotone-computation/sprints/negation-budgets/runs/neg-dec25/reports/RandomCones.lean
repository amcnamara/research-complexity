import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

noncomputable section
namespace RandomCones

open Finset

variable {X : Type*} [Fintype X]

/-- P and Q are the positive and negative parts of the law. A weighted
    mixture over choices of the active vertex set is allowed in X. -/
theorem cheap {P Q f : X → ℝ} {A e L : ℝ}
    (nq : ∀ x, 0 ≤ Q x) (ha : 0 ≤ A) (cap : ∀ x, f x ≤ A)
    (mass : ∑ x, Q x ≤ e)
    (small : ∑ x, (P x - Q x) * f x ≤ L) :
    ∑ x, P x * f x ≤ L + e * A := by
  have hq : ∑ x, Q x * f x ≤ e * A := by
    calc
      _ ≤ ∑ x, Q x * A := sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (cap x) (nq x)
      _ = (∑ x, Q x) * A := (sum_mul _ _ _).symm
      _ ≤ e * A := mul_le_mul_of_nonneg_right mass ha
  simp_rw [sub_mul] at small
  rw [sum_sub_distrib] at small
  linarith

/-- Every successful draw contributes a cheap valid flag or meets a
    charged triple. hit is a union bound on the latter event. -/
theorem tail {P Q f hit : X → ℝ} {A e L s b : ℝ}
    (np : ∀ x, 0 ≤ P x) (nq : ∀ x, 0 ≤ Q x)
    (ha : 0 ≤ A) (cap : ∀ x, f x ≤ A)
    (total : 1 ≤ ∑ x, P x) (mass : ∑ x, Q x ≤ e)
    (small : ∑ x, (P x - Q x) * f x ≤ L)
    (cover : ∀ x, s ≤ f x + hit x)
    (rare : ∑ x, P x * hit x ≤ (∑ x, P x) * b)
    (loss : 0 ≤ L + e * A) :
    s ≤ b + L + e * A := by
  have lhs : (∑ x, P x) * s ≤ (∑ x, P x * f x) + ∑ x, P x * hit x := by
    rw [sum_mul, ← sum_add_distrib]
    refine sum_le_sum fun x _ => ?_
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (cover x) (np x)
  have rhs := cheap (P := P) nq ha cap mass small
  have scale := mul_le_mul_of_nonneg_right total loss
  have pos : 0 < ∑ x, P x := by linarith
  apply le_of_mul_le_mul_left _ pos
  simp only [mul_add] at scale ⊢
  linarith

#print axioms cheap
#print axioms tail
end RandomCones
