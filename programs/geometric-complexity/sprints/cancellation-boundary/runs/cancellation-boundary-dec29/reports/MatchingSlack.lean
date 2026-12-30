import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar and finite-sum steps for sections of matching cones. -/
namespace MatchingSlack
open Finset

/-- The gap at one crossing is exact. The next possible value is at least three. -/
theorem oddCost (k D : ℝ) (hk : k = 1 ∨ 3 ≤ k) (cap : k ≤ 2 * D) :
    k - 1 ≤ k * (k - 1) / 2 ∧ k * (k - 1) / 2 ≤ D * (k - 1) := by
  rcases hk with he | h
  · simp [he]
  have h0 : 0 ≤ k - 1 := by linarith
  constructor
  · nlinarith [mul_nonneg (show 0 ≤ k - 2 by linarith) h0]
  · nlinarith [mul_le_mul_of_nonneg_right cap h0]

/-- This is used for columns, dual combinations and the nonnegative
    multipliers after coupling the blocks. -/
theorem combine {ι : Type*} [Fintype ι] (D c : ℝ) (hD : 1 ≤ D) (hc : 0 ≤ c)
    (a s t : ι → ℝ) (ha : ∀ i, 0 ≤ a i)
    (pair : ∀ i, s i ≤ t i ∧ t i ≤ D * s i) :
    c + ∑ i, a i * s i ≤ c + ∑ i, a i * t i ∧
    c + ∑ i, a i * t i ≤ D * (c + ∑ i, a i * s i) := by
  constructor
  · exact add_le_add le_rfl (sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (pair i).1 (ha i))
  rw [mul_add, mul_sum]
  refine add_le_add (by nlinarith) (sum_le_sum fun i _ => ?_)
  calc
    _ ≤ a i * (D * s i) := mul_le_mul_of_nonneg_left (pair i).2 (ha i)
    _ = _ := by ring

/-- Mixing cone generators on both sides keeps the original feature set.
    The two outer lists are independent and may contain repeated entries. -/
theorem mix {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]
    (x : I → ℝ) (y : J → ℝ) (a : I → K → ℝ) (b : J → K → ℝ) :
    (∑ i, x i * ∑ j, y j * ∑ k, a i k * b j k) =
    ∑ k, (∑ i, x i * a i k) * (∑ j, y j * b j k) := by
  symm
  simp only [sum_mul, mul_sum]
  rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  exact sum_congr rfl fun k _ => by ring

#print axioms oddCost
#print axioms combine
#print axioms mix

end MatchingSlack
