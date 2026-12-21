import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace MatchingPanelCheck
open Real Finset

/-- Gaussian integration at a small nonnegative eigenvalue. -/
theorem logCost (x : ℝ) (hx : 0 ≤ x) (hs : x ≤ 1/2) :
    -(log (1-x))/2 ≤ x := by
  have h : 0 < 1-x := by linarith
  have h1 := log_le_sub_one_of_pos (inv_pos.mpr h)
  rw [log_inv] at h1
  have h2 := mul_le_mul_of_nonneg_left h1 h.le
  rw [mul_sub, mul_inv_cancel₀ h.ne', mul_one] at h2
  apply le_of_mul_le_mul_left _ h
  nlinarith

theorem moment {ι : Type*} (s : Finset ι) (t : ℝ) (v : ι → ℝ)
    (small : ∀ i ∈ s, 2*t*(v i)^2 ≤ 1/2) (ht : 0 ≤ t) :
    (∑ i ∈ s, -(log (1-2*t*(v i)^2))/2) ≤ 2*t*(∑ i ∈ s, (v i)^2) := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  exact logCost _ (mul_nonneg (by linarith) (sq_nonneg _)) (small i hi)

/-- Summing a pairwise block coherence estimate. -/
theorem cross {ι : Type*} (s : Finset ι) (w : ι → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, w i * w j) ≤ (s.card : ℝ)*(∑ i ∈ s, (w i)^2) := by
  have h : (∑ i ∈ s, ∑ j ∈ s, w i * w j) ≤
      ∑ i ∈ s, ∑ j ∈ s, ((w i)^2/2 + (w j)^2/2) := by
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    nlinarith [sq_nonneg (w i - w j)]
  refine h.trans (le_of_eq ?_)
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum, div_eq_mul_inv, ← sum_mul]
  ring

#print axioms logCost
#print axioms moment
#print axioms cross
end MatchingPanelCheck
