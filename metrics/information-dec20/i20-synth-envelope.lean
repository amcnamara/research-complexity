import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace MixedPosteriors
open Finset

/-- The two conditional entropy deficits agree given the local chain rules.
h i denotes the entropy of the first i Alice letters and remaining Bob letters. -/
theorem opposite (n : ℕ) (h x s : ℕ → ℝ) (fullX fullS : ℝ)
    (localId : ∀ i < n, x i - s i = h (i+1) - h i)
    (fullId : fullX - fullS = h n - h 0) :
    (∑ i ∈ range n, x i) - fullX = (∑ i ∈ range n, s i) - fullS := by
  have sum : ∑ i ∈ range n, (x i - s i) = h n - h 0 := by
    calc
      _ = ∑ i ∈ range n, (h (i+1) - h i) :=
        sum_congr rfl (fun i hi => localId i (mem_range.mp hi))
      _ = _ := sum_range_sub h n
  rw [sum_sub_distrib] at sum
  linarith

/-- A budget for all wrong-direction information increments, with no factor
depending on the number of steps. -/
theorem allTurns (m : ℕ) (D wrong tilted : ℕ → ℝ)
    (step : ∀ i < m, wrong i = D i - D (i+1) + tilted i)
    (last : 0 ≤ D m) :
    ∑ i ∈ range m, wrong i ≤ D 0 + ∑ i ∈ range m, tilted i := by
  have h : ∑ i ∈ range m, (wrong i + (D (i+1) - D i)) =
      ∑ i ∈ range m, tilted i := by
    exact sum_congr rfl fun i hi => by linarith [step i (mem_range.mp hi)]
  rw [sum_add_distrib, sum_range_sub] at h
  linarith

#print axioms opposite
#print axioms allTurns
end MixedPosteriors
