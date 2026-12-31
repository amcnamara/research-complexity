import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Local algebra in the necessary contact bound at a joint record.
    All coordinates share the same signed coefficients and the same padding. -/
namespace TangentBudget
open Finset
variable {J : Type} [Fintype J]

/-- The centered directions preserve the old generator. -/
theorem centered (u : ℝ) (x : J → ℝ) :
    (u - ∑ j, x j) + (∑ j, (u + x j)) = ((Fintype.card J : ℝ) + 1) * u := by
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul]
  ring

/-- The coefficient of the old generator is independent of the price coordinate. -/
theorem paid (u c : ℝ) (x a : J → ℝ) :
    c * (u - ∑ j, x j) + (∑ j, (c + a j) * (u + x j)) =
    (((Fintype.card J : ℝ) + 1) * c + ∑ j, a j) * u + ∑ j, a j * x j := by
  have h : (∑ j, (c + a j) * (u + x j)) =
      c * (∑ j, (u + x j)) + (∑ j, a j) * u + ∑ j, a j * x j := by
    rw [mul_sum, sum_mul, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    ring
  rw [h]
  linear_combination c * centered u x

theorem nonnegative (u c : ℝ) (x a : J → ℝ)
    (minus : (∑ j, x j) ≤ u) (plus : ∀ j, -u ≤ x j)
    (hc : 0 ≤ c) (ha : ∀ j, -a j ≤ c) :
    0 ≤ c * (u - ∑ j, x j) ∧ ∀ j, 0 ≤ (c + a j) * (u + x j) := by
  refine ⟨mul_nonneg hc (sub_nonneg.mpr minus), fun j => ?_⟩
  exact mul_nonneg (by linarith [ha j]) (by linarith [plus j])

/-- One exposure coefficient can dominate all local corrections. -/
theorem absorb (s t a k b : ℝ) (h : s = k + a * t) (ha : -a ≤ b) :
    0 ≤ a + b ∧ s + b * t = k + (a + b) * t := by
  constructor
  · linarith
  · rw [h]
    ring

/-- A tight contact with positive target reading separates every padding. -/
theorem persistent (s t h b : ℝ) (paired : t = s + h)
    (tight : t = 0) (bad : 0 < h) : s + b * t < 0 := by
  rw [tight, mul_zero]
  linarith

/-- A single missing position must pay on its whole cap. -/
theorem cap (v rest gap eta : ℝ) (hv : 0 ≤ v) (hr : 0 ≤ rest)
    (test : -v + rest = gap - eta) : max 0 (eta - gap) ≤ v :=
  max_le hv (by linarith)

/-- This argument uses only the one record budget. -/
theorem record (s e gone extra low loss : ℝ)
    (bound : low ≤ s + e - gone + extra) (rec : s - low ≤ loss) :
    gone - e - loss ≤ extra := by linarith

#print axioms centered
#print axioms paid
#print axioms nonnegative
#print axioms absorb
#print axioms persistent
#print axioms cap
#print axioms record
end TangentBudget
