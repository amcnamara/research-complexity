import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- Count a program once per input, even when it occupies many slots.
   Here 'err x p' indicates a frequently used, failing program on x. -/
namespace ReaderCoverage
open Finset
variable {X P : Type*} [Fintype X] [Fintype P]

theorem incidence (use err : X → P → ℕ) (q j t : ℕ)
    (budget : ∀ x, ∑ p, use x p ≤ q)
    (exception : ∀ p, ∑ x, err x p ≤ j)
    (popular : ∀ p, 0 < ∑ x, err x p → t ≤ ∑ x, use x p) :
    t * (∑ x, ∑ p, err x p) ≤ j * (Fintype.card X * q) := by
  have byProgram (p : P) :
      t * (∑ x, err x p) ≤ j * (∑ x, use x p) := by
    rcases Nat.eq_zero_or_pos (∑ x, err x p) with hz | hp
    · rw [hz, mul_zero]
      exact Nat.zero_le _
    · rw [mul_comm t]
      exact Nat.mul_le_mul (exception p) (popular p hp)
  have cost : ∑ x, ∑ p, use x p ≤ Fintype.card X * q := by
    simpa using (sum_le_sum (s := univ) fun x _ => budget x)
  calc
    _ = ∑ p, t * (∑ x, err x p) := by rw [sum_comm, mul_sum]
    _ ≤ ∑ p, j * (∑ x, use x p) := sum_le_sum fun p _ => byProgram p
    _ = j * (∑ x, ∑ p, use x p) := by rw [← mul_sum, sum_comm]
    _ ≤ _ := Nat.mul_le_mul_left _ cost

theorem coverage (use err : X → P → ℕ) (q j t b a : ℕ) (rare : X → ℕ)
    (budget : ∀ x, ∑ p, use x p ≤ q)
    (exception : ∀ p, ∑ x, err x p ≤ j)
    (popular : ∀ p, 0 < ∑ x, err x p → t ≤ ∑ x, use x p)
    (pointwise : ∀ x, a ≤ rare x + b * (∑ p, err x p)) :
    t * (Fintype.card X * a) ≤
      t * (∑ x, rare x) + b * (j * (Fintype.card X * q)) := by
  have h : Fintype.card X * a ≤ (∑ x, rare x) + b * (∑ x, ∑ p, err x p) := by
    simpa [sum_add_distrib, ← mul_sum]
      using (sum_le_sum (s := univ) fun x _ => pointwise x)
  refine le_trans (Nat.mul_le_mul_left t h) ?_
  rw [mul_add, mul_left_comm t b]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left b
    (incidence use err q j t budget exception popular)) _

#print axioms incidence
#print axioms coverage
end ReaderCoverage
