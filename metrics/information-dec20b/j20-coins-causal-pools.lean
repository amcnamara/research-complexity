import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace CausalPools
open Finset

/-- A bound on every translation error transfers to the difference from
the uniform average, unnormalized by the size of the index set. -/
theorem averaging {ι : Type} [Fintype ι] (p b : ℝ) (q : ι → ℝ)
    (h : ∀ i, |p - q i| ≤ b) :
    |(∑ _i : ι, p) - (∑ i, q i)| ≤ ∑ _i : ι, b := by
  rw [← sum_sub_distrib]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => h i)

/-- Three residue errors retain the required slack in the miss rate. -/
theorem slack (m d : ℝ) (h : m ≤ 7/24) (hd : d ≤ 1/72) :
    m + 3*d ≤ 1/3 := by linarith

#print axioms averaging
#print axioms slack
end CausalPools
