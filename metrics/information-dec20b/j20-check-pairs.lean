import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairsCheck
open Finset

/-- Variance with zero-sum slot coefficients and constant off-diagonal
covariance. Used on the nonrequest side with disjoint samples. -/
theorem calibration {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a : ι → ℝ) (v c : ℝ) (ha : ∑ i, a i = 0) :
    (∑ i, ∑ j, a i * a j * (if i = j then v else c)) =
      (v-c) * ∑ i, a i ^ 2 := by
  have row (i : ι) :
      (∑ j, a i * a j * (if i = j then v else c)) =
      (v-c) * a i ^ 2 := by
    calc
      _ = ∑ j, ((if i = j then (v-c)*a i^2 else 0) + a i * a j * c) := by
        apply sum_congr rfl
        intro j _
        by_cases h : i = j
        · subst j
          simp
          ring
        · simp [h]
      _ = _ := by rw [sum_add_distrib, ← sum_mul, ← mul_sum, ha]; simp
  simp_rw [row, mul_sum]

/-- Transfer of averaged pin information when a local draw contracts
the initial information by at most the non-erasure probability. -/
theorem erased (prior used left : ℝ)
    (split : prior = used + left)
    (budget : used ≤ 3 / 10 * prior) :
    7 / 10 * prior ≤ left := by
  linarith

#print axioms calibration
#print axioms erased
end PairsCheck
