import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The finite induction in (11), including zero supplies. All constants
can be chosen rational. W h i is the cost at rank h from rank i. -/
namespace CrossingRepair

open Finset

theorem cascade {H : ℕ} {eps : ℚ} (ep : 0 ≤ eps)
    (B E : ℕ → ℚ) (W : ℕ → ℕ → ℚ)
    (wn : ∀ h i, i < h → h ≤ H → 0 ≤ W h i)
    (budget : ∀ h, h ≤ H → 3 * (∑ i ∈ range h, W h i * B i) ≤ B h)
    (step : ∀ h, h ≤ H →
      E h ≤ eps * B h + ∑ i ∈ range h, W h i * (E i + eps * B i)) :
    ∀ h, h ≤ H → E h ≤ 2 * eps * B h := by
  intro h
  induction h using Nat.strong_induction_on with
  | h h ih =>
    intro hh
    have comparison :
        (∑ i ∈ range h, W h i * (E i + eps * B i)) ≤
          ∑ i ∈ range h, (eps * 3) * (W h i * B i) := by
      refine sum_le_sum fun i hi => ?_
      have il := mem_range.mp hi
      calc
        _ ≤ W h i * (2 * eps * B i + eps * B i) :=
          mul_le_mul_of_nonneg_left
            (add_le_add (ih i il (il.le.trans hh)) le_rfl) (wn h i il hh)
        _ = _ := by ring
    rw [← Finset.mul_sum] at comparison
    linarith only [comparison, step h hh, mul_le_mul_of_nonneg_left (budget h hh) ep]

/-- Sufficient conditions for the budget, separating the cost of a list
from the growth ratio of the available units. -/
theorem budgetOfGrowth {h : ℕ} {B W rate : ℕ → ℚ}
    (bh : 0 ≤ B h)
    (hw : ∀ i < h, 0 ≤ W i)
    (growth : ∀ i < h, B i ≤ rate i * B h)
    (charge : 3 * (∑ i ∈ range h, W i * rate i) ≤ 1) :
    3 * (∑ i ∈ range h, W i * B i) ≤ B h := by
  have cmp : (∑ i ∈ range h, W i * B i) ≤
      ∑ i ∈ range h, W i * rate i * B h := by
    refine sum_le_sum fun i hi => ?_
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (growth i (mem_range.mp hi)) (hw i (mem_range.mp hi))
  rw [← Finset.sum_mul] at cmp
  linarith [mul_le_mul_of_nonneg_right charge bh]

#print axioms cascade
#print axioms budgetOfGrowth
end CrossingRepair
