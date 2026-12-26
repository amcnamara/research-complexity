import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SwitchEstimate
open Finset

/-- One term gives a lower bound by a single selected path.
All allowed hidden paths are retained in the true contraction. -/
theorem estimate {ι : Type} [Fintype ι] (f : ι → ℝ) (z : ι)
    (q c : ℝ) (nonneg : ∀ i, 0 ≤ f i) (selected : q ≤ f z)
    (each : ∀ i, f i ≤ c*q) :
    q ≤ (∑ i, f i) ∧ (∑ i, f i) ≤ Fintype.card ι * c * q := by
  constructor
  · exact selected.trans (single_le_sum (fun i _ => nonneg i) (mem_univ z))
  · calc
      _ ≤ ∑ _i : ι, c*q := sum_le_sum fun i _ => each i
      _ = _ := by simp [mul_assoc]

/-- Ordinary orientation: choosing within a factor two still controls
the contribution in either state. -/
theorem ordinary (x y : ℝ) (hx : 0 ≤ x) (hy : y ≤ 2*x) :
    max x y ≤ 2*x := max_le (by linarith) hy

/-- Summation over a boundary index of dimension two. -/
theorem boundary {I J : Type} [Fintype I] [Fintype J]
    (a : I → Bool → ℝ) (b : Bool → J → ℝ) :
    (∑ i, ∑ x, ∑ j, a i x * b x j) =
    ∑ x, (∑ i, a i x) * (∑ j, b x j) := by
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]

#print axioms estimate
#print axioms ordinary
#print axioms boundary
end SwitchEstimate
