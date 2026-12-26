import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Finset

namespace VisibleGaps

/-- Rows with the same local history can reuse the same suffix factors.
    The row-dependent choice of class costs a *sum* of the column counts. -/
theorem assemble {X Y C I : Type*} [Fintype C] [Fintype I] [DecidableEq C]
    (group : X → C) (left : C → X → I → ℝ) (right : C → Y → I → ℝ) (x : X) (y : Y) :
    (∑ c : C, ∑ i : I, (if group x = c then left c x i else 0) * right c y i) =
    ∑ i : I, left (group x) x i * right (group x) y i := by
  rw [Finset.sum_eq_single (group x)]
  · simp
  · intro c _ h
    simp [Ne.symm h]
  · simp

/-- Summing squared errors on disjoint rows, with local error budgets
    proportional to mass. The omitted rows need only a mass bound. -/
theorem rowBudget {C : Type*} [Fintype C] (loss mass : C → ℝ)
    (omitted eps budget : ℝ)
    (h : ∀ c, loss c ≤ eps^2 * mass c)
    (hm : ∑ c, mass c ≤ 1) (ho : omitted ≤ budget) :
    omitted + ∑ c, loss c ≤ budget + eps^2 := by
  have hsum : ∑ c, loss c ≤ eps^2 * ∑ c, mass c := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun c _ => h c
  linarith only [ho, hsum, mul_le_mul_of_nonneg_left hm (sq_nonneg eps)]

/-- Number of blocks in a suffix increases by one when the last block
    is occupied independently. This is the scalar tail recurrence. -/
theorem trailing (p : ℝ) (h : 0 ≤ p) (v : ℕ → ℝ)
    (initial : v 0 ≤ 1) (step : ∀ m, v (m+1) ≤ v m * p) (m : ℕ) :
    v m ≤ p^m := by
  induction m with
  | zero => simpa
  | succ m ih =>
    rw [pow_succ]
    exact (step m).trans (mul_le_mul_of_nonneg_right ih h)

#print axioms assemble
#print axioms rowBudget
#print axioms trailing
end VisibleGaps
