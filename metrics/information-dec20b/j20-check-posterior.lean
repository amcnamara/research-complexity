import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace PosteriorReview

/-- Oppositely ordered hybrid entropies on all cuts. -/
theorem hybrid {n : ℕ} (z s x : ℕ → ℝ)
    (h : ∀ i, i < n → z (i+1) - z i = x i - s i) :
    (∑ i ∈ Finset.range n, x i) - z n =
      (∑ i ∈ Finset.range n, s i) - z 0 := by
  have t : z n - z 0 = ∑ i ∈ Finset.range n, (x i - s i) := by
    rw [← Finset.sum_range_sub z]
    exact Finset.sum_congr rfl fun i hi => h i (Finset.mem_range.mp hi)
  rw [Finset.sum_sub_distrib] at t
  linarith

/-- The increment on the two sides differs exactly by the difference
of the two conditional total correlations. -/
theorem increments (sx xx joint hs hx a b : ℝ)
    (chain : a - hx = b - hs) :
    (joint - xx - b) - (joint - sx - a) = (sx-hs) - (xx-hx) := by
  linarith

/-- Revealing which input channel was used costs nothing about
the auxiliary itself, and the constant channel gives no dependence. -/
theorem reserve (l raw shown dependence paid : ℝ)
    (keep : dependence ≤ (1-l)*raw) (identity : raw = paid + dependence)
    (bound : paid ≤ shown) : l*raw ≤ shown := by
  linarith

#print axioms hybrid
#print axioms increments
#print axioms reserve
end PosteriorReview
