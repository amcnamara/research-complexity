import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace PatternErasure
open Finset

/-- Each pattern uses its own observation map. -/
theorem totalCharge {X A Y : Type} [Fintype X] [Fintype A] [Fintype Y]
    [DecidableEq Y] (p : X → ℝ) (q : A → X → ℝ) (view : A → X → Y)
    (cost : A → Y → ℝ)
    (total : ∀ x, ∑ a, q a x = p x)
    (balance : ∀ a y,
      (∑ x, if view a x = y then p x else 0) * cost a y =
        ∑ x, if view a x = y then q a x else 0) :
    ∑ x, p x * (∑ a, cost a (view a x)) = ∑ x, p x := by
  have h (a : A) : (∑ x, p x * cost a (view a x)) = ∑ x, q a x := by
    have hh := sum_congr (s₁ := (univ : Finset Y)) rfl (fun y _ => balance a y)
    simp_rw [sum_mul, ite_mul, zero_mul] at hh
    rw [sum_comm, sum_comm (s := (univ : Finset Y))] at hh
    simpa using hh
  simp_rw [mul_sum]
  rw [sum_comm]
  simp_rw [h]
  rw [sum_comm]
  simp_rw [total]

/-- The ratio of the full and erased posteriors is the ratio of
conditional probabilities of the erased assignment. -/
theorem gain (q p Q P : ℝ) (hp : p ≠ 0) (hq : Q ≠ 0) :
    (q / p) / (Q / P) = (q / Q) / (p / P) := by
  field_simp
  exact Or.inl (mul_comm Q p)

/-- The tail argument only needs a first moment. -/
theorem retained {A : Type} [Fintype A] (p : ℝ) (charge mass : A → ℝ)
    (M : ℝ) (hp : 0 < p)
    (htotal : ∑ a, mass a = p)
    (h : ∀ a, p * charge a ≤ M * mass a) : ∑ a, charge a ≤ M := by
  have H := sum_le_sum (s := univ) fun a _ => h a
  rw [← mul_sum, ← mul_sum, htotal, mul_comm M] at H
  exact le_of_mul_le_mul_left H hp

#print axioms totalCharge
#print axioms gain
#print axioms retained
end PatternErasure
