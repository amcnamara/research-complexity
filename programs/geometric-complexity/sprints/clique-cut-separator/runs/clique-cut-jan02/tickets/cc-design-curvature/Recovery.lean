import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Calibration of a record at one cell, followed by count recovery. -/
namespace CellRecovery
open Finset

/-- A strict deficit paid by many records still gives one with a good
    ratio. There is no dependence on their number. -/
theorem chooseTerm {I : Type*} [Fintype I] (paid err : I → ℝ)
    (large : 4 * ∑ i, err i < ∑ i, paid i) :
    ∃ i, 4 * err i < paid i := by
  by_contra! h
  rw [mul_sum] at large
  exact (not_le_of_gt large) (sum_le_sum (fun i _ => h i))

/-- In the same cell the coefficient in the derivative is the strict
    reading up to evaluations on three ties. -/
theorem within (e base first second coeff paid : ℝ)
    (mixed : coeff = second - first - base + paid)
    (b : 0 ≤ base ∧ base ≤ e) (f : 0 ≤ first ∧ first ≤ e)
    (s : 0 ≤ second ∧ second ≤ e) : |coeff - paid| ≤ 2*e := by
  rw [abs_le]
  constructor <;> linarith

/-- Across two cells the four evaluations are all on ties. -/
theorem across (e a b c d : ℝ)
    (ha : 0 ≤ a ∧ a ≤ e) (hb : 0 ≤ b ∧ b ≤ e)
    (hc : 0 ≤ c ∧ c ≤ e) (hd : 0 ≤ d ∧ d ≤ e) :
    |a - b - c + d| ≤ 2*e := by
  rw [abs_le]
  constructor <;> linarith

/-- A sampled row of the quadratic determines the insertion difference
    on every word. Here the errors include signed coordinate changes. -/
theorem extend {I : Type*} [Fintype I] (g : I → ℝ)
    (base e : ℝ) (b : |base| ≤ e) (ok : ∀ i, |g i| ≤ 2*e) :
    |base + ∑ i, g i| ≤ (1 + 2*(Fintype.card I : ℝ))*e := by
  have h : ∑ i, |g i| ≤ (Fintype.card I : ℝ) * (2*e) := by
    simpa using sum_le_sum (s := (univ : Finset I)) (fun i _ => ok i)
  have s := abs_sum_le_sum_abs g (univ : Finset I)
  apply (abs_add_le _ _).trans
  linarith

/-- The intervals for distinct integral answers are disjoint. -/
theorem distinguish (a b val paid e : ℝ) (step : 1 ≤ b-a)
    (ep : 0 ≤ e) (gap : 4*e < paid)
    (ha : |val - (a-1)*paid| ≤ e)
    (hb : |val - (b-1)*paid| ≤ e) : False := by
  rw [abs_le] at ha hb
  have p : 0 < paid := by linarith
  nlinarith [mul_le_mul_of_nonneg_right step p.le]

/-- Every summand agrees with at least one of the swaps. Sum over
    those swaps, even if the agreeing swap differs across summands. -/
theorem swaps {I J : Type*} [Fintype I] [Fintype J]
    (bad : I → ℝ) (tie : I → J → ℝ) (e : ℝ)
    (nonneg : ∀ i j, 0 ≤ tie i j) (same : ∀ i, ∃ j, bad i = tie i j)
    (small : ∀ j, ∑ i, tie i j ≤ e) :
    ∑ i, bad i ≤ (Fintype.card J : ℝ)*e := by
  calc
    ∑ i, bad i ≤ ∑ i, ∑ j, tie i j := by
      apply sum_le_sum
      intro i _
      obtain ⟨j, hj⟩ := same i
      rw [hj]
      exact single_le_sum (f := tie i) (fun k _ => nonneg i k) (mem_univ j)
    _ = ∑ j, ∑ i, tie i j := sum_comm
    _ ≤ ∑ _j : J, e := sum_le_sum (fun j _ => small j)
    _ = _ := by simp

#print axioms chooseTerm
#print axioms within
#print axioms across
#print axioms extend
#print axioms distinguish
#print axioms swaps
end CellRecovery
