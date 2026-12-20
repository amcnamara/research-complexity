import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WalshProfile
open Finset

/-- First expand by centered positions, then isolate the all-fair term
    and each telescoping error in those positions. -/
theorem expand {ι : Type*} [LinearOrder ι] (s : Finset ι)
    (x m u e : ι → ℝ) (split : ∀ i, x i = (u i+e i)+m i) :
    (∏ i ∈ s, x i) =
      ∑ t ∈ s.powerset, ((∏ i ∈ t, u i) +
        ∑ i ∈ t, e i * (∏ j ∈ t with j < i, (u j+e j)) * ∏ j ∈ t with i < j, u j)
        * ∏ j ∈ s \ t, m j := by
  simp_rw [split]
  rw [prod_add (fun i => u i+e i) m s]
  apply sum_congr rfl
  intro t _
  rw [prod_add_ordered t u e]

/-- A fixed group contributes a centered family of linear tests.
    Distinct sets of groups have zero cross moment. -/
theorem orthogonalSum {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (K : ι → ι → ℝ) (off : ∀ i j, i ≠ j → K i j = 0) :
    (∑ i ∈ s, ∑ j ∈ s, K i j) = ∑ i ∈ s, K i i := by
  apply sum_congr rfl
  intro i hi
  exact sum_eq_single_of_mem i hi (fun j _ hj => off i j (Ne.symm hj))

/-- Expected squared L² norm of one random block density. -/
theorem blockCost (eps letters : ℝ) :
    (1-eps)*1 + eps*letters = 1 + eps*(letters-1) := by ring

#print axioms expand
#print axioms orthogonalSum
#print axioms blockCost
end WalshProfile
