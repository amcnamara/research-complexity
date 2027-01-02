import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseReadings
open Finset

theorem sqrtStep (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x-y)^2 ≤ |x^2-y^2| := by
  by_cases h : y ≤ x
  · apply le_trans _ (le_abs_self _)
    nlinarith [mul_nonneg hy (sub_nonneg.mpr h)]
  · apply le_trans _ (neg_le_abs _)
    nlinarith [mul_nonneg hx (sub_nonneg.mpr (le_of_not_ge h))]

/-- Use eigenbasis overlaps as nonnegative weights. -/
theorem weighted {I : Type*} (s : Finset I) (w f : I → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i*f i)^2 ≤ (∑ i ∈ s, w i)*(∑ i ∈ s, w i*(f i)^2) := by
  have h : 0 ≤ ∑ i ∈ s, ∑ j ∈ s,
      ((w i*(f i)^2)*w j-2*(w i*f i)*(w j*f j)+w i*(w j*(f j)^2)) := by
    refine sum_nonneg fun i hi => sum_nonneg fun j hj => ?_
    have p := mul_nonneg (mul_nonneg (pos i hi) (pos j hj)) (sq_nonneg (f i-f j))
    linarith only [p]
  simp_rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← sum_mul, ← mul_sum] at h
  linarith

/-- Total error rank has both caps, so the endpoint loses at
least one dimension even if many extra products are admitted. -/
theorem width (s k u t : ℝ) (hk : 0 ≤ k) (hs : k ≤ s) (hu : k ≤ u+3)
    (ep : (u+4)*t^2 ≤ k) : (s+1)*t^2 ≤ s := by
  have h : (k+1)*t^2 ≤ k := by
    linarith only [ep, mul_le_mul_of_nonneg_right hu (sq_nonneg t)]
  have h' : t^2 ≤ 1 := by
    by_contra! h'
    nlinarith [mul_nonneg hk (sub_nonneg.mpr h'.le)]
  linarith only [h, mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr h')]

theorem endpoint (s t e : ℝ) (hs : 0 ≤ s) (small : 2*(s+1)*e < 1)
    (low : 1-e ≤ t) (high : (s+1)*t^2 ≤ s) : False := by
  have h : 1-2*e ≤ t^2 := by nlinarith [sq_nonneg (t-1)]
  linarith [mul_le_mul_of_nonneg_left h (by linarith : 0 ≤ s+1)]

theorem project (e p v : ℝ)
    (hv : |v| ≤ p*e) (h : p*e < 1) : 0 < 1-v ∧ -1-v < 0 := by
  obtain ⟨ha,hb⟩ := abs_le.mp hv
  exact ⟨by linarith, by linarith⟩

#print axioms sqrtStep
#print axioms weighted
#print axioms width
#print axioms endpoint
#print axioms project
end DenseReadings
