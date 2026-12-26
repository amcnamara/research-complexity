import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace GridSelection
open Finset
variable {ι : Type*}

/-- Charge double incidences using the full list length and a local cutoff. -/
theorem doubleIncidences (S : Finset ι) (m hits : ι → ℝ) {u budget : ℝ}
    (u0 : 0 ≤ u) (nonneg : ∀ j ∈ S, 0 ≤ m j)
    (total : ∑ j ∈ S, m j ≤ budget)
    (byPairs : ∀ j ∈ S, hits j ≤ (m j)^2)
    (localCut : ∀ j ∈ S, u < m j → hits j = 0) :
    ∑ j ∈ S, hits j ≤ u * budget := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left total u0)
  rw [mul_sum]
  apply sum_le_sum
  intro j hj
  rcases le_or_gt (m j) u with h | h
  · exact le_trans (byPairs j hj) (by
      rw [sq]
      exact mul_le_mul_of_nonneg_right h (nonneg j hj))
  · rw [localCut j hj h]
    exact mul_nonneg u0 (nonneg j hj)

/-- Aggregate a pointwise chord estimate under a fair conditional law.
Here r is the square root of the cutoff, and z is the exponential moment
integrand. The two pointwise and mean estimates are hypotheses. -/
theorem averageChord (S : Finset ι) (w y z : ι → ℝ) {r : ℝ}
    (r1 : 1 ≤ r) (nw : ∀ i ∈ S, 0 ≤ w i) (total : ∑ i ∈ S, w i = 1)
    (mean : ∑ i ∈ S, w i * y i ≤ r)
    (chord : ∀ i ∈ S, r^2 * z i ≤ r^2 + (r-1) * y i) :
    ∑ i ∈ S, w i * z i ≤ 2 := by
  have h : ∀ i ∈ S, r^2 * (w i * z i) ≤
      r^2 * w i + (r-1) * (w i * y i) := by
    intro i hi
    linarith only [mul_le_mul_of_nonneg_left (chord i hi) (nw i hi)]
  have avg := sum_le_sum h
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, total] at avg
  have hr : 0 < r := by linarith only [r1]
  apply le_of_mul_le_mul_left _ (pow_pos hr 2)
  linarith only [avg, hr, mul_le_mul_of_nonneg_left mean (sub_nonneg.mpr r1)]

/-- Small class intersections in one complete component, for (12).
The cutoff is c² and the component side length is s. -/
theorem smallRectangles (S : Finset ι) (x y : ι → ℝ) {s c : ℝ}
    (c0 : 0 ≤ c) (nx : ∀ i ∈ S, 0 ≤ x i) (ny : ∀ i ∈ S, 0 ≤ y i)
    (rows : ∑ i ∈ S, x i ≤ s) (cols : ∑ i ∈ S, y i ≤ s)
    (small : ∀ i ∈ S, x i * y i ≤ c^2) :
    ∑ i ∈ S, x i * y i ≤ c * s := by
  have term : ∀ i ∈ S, 2 * (x i * y i) ≤ c * (x i + y i) := by
    intro i hi
    have hxy := mul_nonneg (nx i hi) (ny i hi)
    apply le_of_sq_le_sq _ (mul_nonneg c0 (add_nonneg (nx i hi) (ny i hi)))
    nlinarith only [mul_le_mul_of_nonneg_left (small i hi) hxy,
      mul_nonneg (sq_nonneg c) (sq_nonneg (x i - y i))]
  have h := sum_le_sum term
  rw [← mul_sum, ← mul_sum, sum_add_distrib] at h
  linarith only [h, mul_le_mul_of_nonneg_left (add_le_add rows cols) c0]

#print axioms doubleIncidences
#print axioms averageChord
#print axioms smallRectangles
end GridSelection
