import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace MenuCheck

/-- Sum the one-layer bound with only one total-correlation correction. -/
theorem chain (L : ℕ) (layer required tc : ℕ → ℝ)
    (step : ∀ i < L, required i ≤ layer i + (tc (i+1)-tc i)) :
    ∑ i ∈ range L, required i ≤ (∑ i ∈ range L, layer i) + tc L - tc 0 := by
  have h : ∑ i ∈ range L, required i ≤
      ∑ i ∈ range L, (layer i + (tc (i+1)-tc i)) := by
    exact sum_le_sum fun i hi => step i (mem_range.mp hi)
  rw [sum_add_distrib, sum_range_sub] at h
  linarith

/-- Triangular saving over an interval of any mesh. -/
theorem triangle (L : ℕ) (v : ℕ → ℝ) (p : ℝ) (first : v 0 = p) :
    (v L-p)^2/24 ≤
      ∑ i ∈ range L, (v (i+1)-v i)*(v (i+1)-p)/12 := by
  let a (i : ℕ) := (v i-p)^2/24
  have h : ∑ i ∈ range L, (a (i+1)-a i) ≤
      ∑ i ∈ range L, (v (i+1)-v i)*(v (i+1)-p)/12 := by
    apply sum_le_sum
    intro i _
    dsimp [a]
    nlinarith [sq_nonneg (v (i+1)-v i)]
  rw [sum_range_sub] at h
  dsimp [a] at h
  simpa [first] using h

#print axioms chain
#print axioms triangle
end MenuCheck
