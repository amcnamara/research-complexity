import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OrderedPins
open Finset

/-- A rank threshold with a strict improvement on the low side. The
penalty absorbs the exceptional tail and uniform approximation errors. -/
theorem rank_step (x neg threshold label cost penalty gain : ℝ)
    (nt : 0 < threshold) (ng : 0 ≤ gain)
    (nn : 0 ≤ x + neg) (nd : 0 ≤ neg)
    (base : cost ≤ label + penalty)
    (low : x ≤ threshold → cost + gain ≤ label + penalty) :
    gain * (threshold - (x + neg)) ≤ threshold * (label + penalty - cost) := by
  by_cases h : x ≤ threshold
  · linarith only [mul_nonneg ng nn, mul_le_mul_of_nonneg_left (low h) nt.le]
  · exact le_trans (mul_nonpos_of_nonneg_of_nonpos ng (by linarith))
      (mul_nonneg nt.le (sub_nonneg.mpr base))

/-- Weights are the probabilities of individual graphs under rejection.
x is the centered missing count. H and h are negative log rejection
probabilities conditioned on the count and the labeled graph respectively.
beta expresses the separation between the mean and the upper tail. -/
theorem arrangement_gap {ι : Type*} (S : Finset ι)
    (p x neg H h penalty : ι → ℝ) (V L gain beta e u : ℝ)
    (nt : 0 < V) (ng : 0 ≤ gain)
    (np : ∀ i ∈ S, 0 ≤ p i) (mass : ∑ i ∈ S, p i = 1)
    (nn : ∀ i ∈ S, 0 ≤ x i + neg i) (nd : ∀ i ∈ S, 0 ≤ neg i)
    (base : ∀ i ∈ S, L ≤ H i + penalty i)
    (low : ∀ i ∈ S, x i ≤ V → L + gain ≤ H i + penalty i)
    (mean : ∑ i ∈ S, p i * (x i + neg i) ≤ V * (1-beta))
    (tail : ∑ i ∈ S, p i * penalty i ≤ e)
    (tree : ∑ i ∈ S, p i * h i ≤ L + u) :
    gain * beta - e - u ≤ ∑ i ∈ S, p i * (H i - h i) := by
  have a : ∑ i ∈ S, gain * (V*p i - p i * (x i + neg i)) ≤
      ∑ i ∈ S, V * (p i * H i + p i * penalty i - L * p i) := by
    refine sum_le_sum fun i hi => ?_
    have t := rank_step (x i) (neg i) V (H i) L (penalty i) gain nt ng
      (nn i hi) (nd i hi) (base i hi) (low i hi)
    linarith only [mul_le_mul_of_nonneg_left t (np i hi)]
  rw [← mul_sum, ← mul_sum, sum_sub_distrib, sum_sub_distrib, sum_add_distrib,
    ← mul_sum, ← mul_sum, mass] at a
  have key : L + gain * beta ≤ (∑ i ∈ S, p i * H i) + e := by
    apply le_of_mul_le_mul_left _ nt
    linarith only [a, mul_le_mul_of_nonneg_left mean ng, mul_le_mul_of_nonneg_left tail nt.le]
  simp_rw [mul_sub (p _) (H _) (h _)]
  rw [sum_sub_distrib]
  linarith only [key, tree]

/-- If the two conditional probabilities agree on every graph, no
strict normalized gap is possible. -/
theorem impossible {ι : Type*} (S : Finset ι) (p H h : ι → ℝ)
    (gap : 0 < ∑ i ∈ S, p i * (H i - h i))
    (symmetric : ∀ i ∈ S, H i = h i) : False := by
  have z : ∑ i ∈ S, p i * (H i - h i) = 0 :=
    sum_eq_zero fun i hi => by rw [symmetric i hi, sub_self, mul_zero]
  exact (ne_of_gt gap) z

#print axioms rank_step
#print axioms arrangement_gap
#print axioms impossible

end OrderedPins
