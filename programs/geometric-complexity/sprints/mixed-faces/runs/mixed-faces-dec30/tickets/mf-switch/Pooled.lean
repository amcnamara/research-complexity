import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PooledSwitch
open Finset

/-- The upper sum cap on a line differs from the sum of lower
bounds by at most the scaled distance to the prescribed endpoint.
Use the transposed statement when the other bank is fixed. -/
theorem line {ι : Type*} (I : Finset ι) (y z : ι → ℝ) (x w cap : ℝ)
    (nonneg : ∀ i ∈ I, 0 ≤ z i) (lower : ∀ i ∈ I, x+y i-w ≤ z i)
    (left : cap ≤ I.card*x) (right : cap ≤ ∑ i ∈ I, y i) :
    cap - ∑ i ∈ I, z i ≤ I.card*x ∧
    cap - ∑ i ∈ I, z i ≤ I.card*(w-x) := by
  constructor
  · exact (sub_le_self _ (sum_nonneg nonneg)).trans left
  · have b : ∑ i ∈ I, (y i-z i) ≤ ∑ _i ∈ I, (w-x) :=
      sum_le_sum (fun i hi => by linarith only [lower i hi])
    rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at b
    linarith only [right, b]

/-- Residual on a pooled coordinate with arbitrary signed label errors.
The entire excess W may sit in this one entry. -/
theorem pooled {ι : Type*} (I : Finset ι) (r d : ι → ℝ) (W m : ℝ)
    (nonneg : 0 ≤ W) (budget : W ≤ m * ∑ i ∈ I, d i)
    (error : ∀ i ∈ I, |r i| ≤ d i) :
    |W + ∑ i ∈ I, r i| ≤ (m+1) * ∑ i ∈ I, d i := by
  have b : -∑ i ∈ I, d i ≤ ∑ i ∈ I, r i := by
    rw [← sum_neg_distrib]
    exact sum_le_sum (fun i hi => (abs_le.mp (error i hi)).1)
  have t : ∑ i ∈ I, r i ≤ ∑ i ∈ I, d i :=
    sum_le_sum (fun i hi => (abs_le.mp (error i hi)).2)
  rw [abs_le, add_mul, one_mul]
  constructor <;> linarith only [nonneg, budget, b, t]

#print axioms line
#print axioms pooled
end PooledSwitch
