import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite steps in the adaptive path proof. -/
open Finset
namespace AdaptivePayments

variable {ι : Type} [Fintype ι]

/-- Conditional independent resampling of the masks at the same column. -/
theorem common_column (w f : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (one : ∑ i, w i = 1) :
    (∑ i, w i * f i)^2 ≤ ∑ i, w i * (f i)^2 := by
  let r := ∑ i, w i * f i
  have h : 0 ≤ ∑ i, (w i * (f i)^2 - 2 * r * (w i * f i) + r^2 * w i) := by
    refine sum_nonneg fun i _ => ?_
    nlinarith [mul_nonneg (hw i) (sq_nonneg (f i - r))]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, one] at h
  change r^2 ≤ _
  change 0 ≤ (∑ i, w i * f i ^ 2) - 2 * r * r + r ^ 2 * 1 at h
  linarith

/-- In the absence of a mutual pair, charge the joined mass to a
forbidden direction. The two witnessing columns need not coincide. -/
theorem one_direction (M : ι → ι → ℝ) (miss : ι → ι → Prop)
    [∀ i j, Decidable (miss i j)]
    (nonneg : ∀ i j, 0 ≤ M i j) (sym : ∀ i j, M i j = M j i)
    (cover : ∀ i j, miss i j ∨ miss j i) (budget : ι → ℝ)
    (row : ∀ i, (∑ j, if miss i j then M i j else 0) ≤ budget i) :
    (∑ i, ∑ j, M i j) ≤ 2 * ∑ i, budget i := by
  let N (i j : ι) := if miss i j then M i j else 0
  have pair (i j : ι) : M i j ≤ N i j + N j i := by
    unfold N
    have hi := nonneg i j
    have hj := nonneg j i
    rcases cover i j with h|h
    · rw [if_pos h]
      split <;> linarith
    · rw [if_pos h, sym i j]
      split <;> linarith
  have sr : (∑ i, ∑ j, N i j) ≤ ∑ i, budget i := sum_le_sum (fun i _ => row i)
  calc
    _ ≤ ∑ i, ∑ j, (N i j + N j i) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => pair i j
    _ = (∑ i, ∑ j, N i j) + (∑ i, ∑ j, N j i) := by simp_rw [sum_add_distrib]
    _ ≤ _ := by rw [sum_comm (f := fun i j => N j i)]; linarith

/-- One coordinate outside the first mask, with a forced column bit. -/
theorem biased (x y z : ℝ) :
    x/4 + y/2 + z/4 = (3/4)*((x+y+z)/3) + (1/4)*y := by ring

theorem mixed (u cost c a scale : ℝ) :
    let h := fun t y : ℝ => cost + scale * (c * (t * (t+1)/2) - a*t*y)
    h u 1 - h u 0 - h 0 1 + h 0 0 = -scale * a * u := by
  dsimp
  ring

#print axioms common_column
#print axioms one_direction
#print axioms biased
#print axioms mixed
end AdaptivePayments
