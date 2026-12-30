import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPayments
open Finset

/-- Double count an incidence matrix whose rows have bounded mass and
whose columns each carry one quarter of the population. -/
theorem fewColumns {α β : Type} (s : Finset α) (p : Finset β)
    (e : α → β → ℕ) (h : ℕ) (hs : 0 < s.card)
    (rows : ∀ i ∈ s, ∑ j ∈ p, e i j ≤ h)
    (cols : ∀ j ∈ p, s.card ≤ 4 * ∑ i ∈ s, e i j) :
    p.card ≤ 4*h := by
  have a : s.card * p.card ≤ s.card * (4*h) := by
    calc
      _ = ∑ _j ∈ p, s.card := by simp [Nat.mul_comm]
      _ ≤ ∑ j ∈ p, (4 * ∑ i ∈ s, e i j) := sum_le_sum cols
      _ = 4 * ∑ i ∈ s, ∑ j ∈ p, e i j := by rw [← mul_sum, sum_comm]
      _ ≤ 4 * ∑ _i ∈ s, h := Nat.mul_le_mul_left _ (sum_le_sum rows)
      _ = _ := by simp; ring
  exact Nat.le_of_mul_le_mul_left a hs

/-- At least half the rows can be retained in a quartile split. -/
theorem retained {α β : Type} (s : Finset α) (p : Finset β)
    (e : α → β → ℕ) (hp : 0 < p.card)
    (cols : ∀ j ∈ p, 4 * ∑ i ∈ s, e i j ≤ s.card)
    (bad : Finset α) (sub : bad ⊆ s)
    (large : ∀ i ∈ bad, p.card ≤ 2 * ∑ j ∈ p, e i j) :
    2 * bad.card ≤ s.card := by
  have a : p.card * (2 * bad.card) ≤ p.card * s.card := by
    calc
      _ = 2 * ∑ _i ∈ bad, p.card := by simp; ring
      _ ≤ 2 * ∑ i ∈ bad, (2 * ∑ j ∈ p, e i j) :=
        Nat.mul_le_mul_left _ (sum_le_sum large)
      _ = 4 * ∑ i ∈ bad, ∑ j ∈ p, e i j := by rw [← mul_sum]; ring
      _ ≤ 4 * ∑ i ∈ s, ∑ j ∈ p, e i j :=
        Nat.mul_le_mul_left _ (sum_le_sum_of_subset sub)
      _ = ∑ j ∈ p, 4 * ∑ i ∈ s, e i j := by rw [← mul_sum, sum_comm]
      _ ≤ ∑ _j ∈ p, s.card := sum_le_sum cols
      _ = _ := by simp
  exact Nat.le_of_mul_le_mul_left a hp

theorem forcesError {f a u v : ℝ} (hf : 0 ≤ f) (hu : u + v < 0)
    (ha : a ≤ v) : f ≠ u + a := by linarith

theorem recoverZero {f a u v : ℝ} (he : f = u + a)
    (hu : 0 ≤ u + v) (ha : v ≤ a) :
    f = 0 ↔ u + v = 0 ∧ a = v := by
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨h, h'⟩
    linarith

/-- Correct digit or inactive row on an allowed one-hot choice. -/
theorem digit (x z q : ℤ) (hx : x = 0 ∨ x = 1)
    (hz : z = 0 ∨ z = 1) (hq : q = 0 ∨ q = 1) :
    let loss := z*(3-2*x) + q*(x-2*z)
    0 ≤ loss ∧ (loss = 0 ↔ z = x*q) := by
  rcases hx with rfl|rfl <;> rcases hz with rfl|rfl <;>
    rcases hq with rfl|rfl <;> decide

theorem cancellation (a M c d q : ℝ) :
    2*M*c + a - M*d - 2*M*c + (M*d - q) = a - q := by ring

theorem rectangle (a b c d : ℝ) :
    a - b ≠ c - d ↔ a - b - c + d ≠ 0 := by
  constructor <;> intro h h' <;> apply h <;> linarith

end MixedPayments
#print axioms MixedPayments.fewColumns
#print axioms MixedPayments.retained
#print axioms MixedPayments.forcesError
#print axioms MixedPayments.recoverZero
#print axioms MixedPayments.digit
#print axioms MixedPayments.cancellation
#print axioms MixedPayments.rectangle
