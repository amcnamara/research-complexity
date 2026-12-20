import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TreeMenuCheck
open Finset

/-- Allocate the common part of a single cell by proportional thinning. -/
theorem thin {I : Type*} (s : Finset I) (p : I → ℝ) (q : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : 0 ≤ q) :
    ∃ f : ℝ, 0 ≤ f ∧ f ≤ 1 ∧ ∑ i ∈ s, f * p i = min q (∑ i ∈ s, p i) := by
  have hw := sum_nonneg hp
  by_cases h : (∑ i ∈ s, p i) ≤ q
  · refine ⟨1, zero_le_one, le_rfl, ?_⟩
    simp [min_eq_right h]
  · have hw' := lt_of_le_of_lt hq (lt_of_not_ge h)
    refine ⟨q/(∑ i ∈ s, p i), div_nonneg hq hw,
      (div_le_one hw').mpr (lt_of_not_ge h).le, ?_⟩
    rw [← mul_sum, div_mul_cancel₀ _ hw'.ne', min_eq_left (lt_of_not_ge h).le]

/-- The signed common mass of one product cell is paid by its
retained signed contribution, its own loss, and any trimmed common mass. -/
theorem localBound (v p c : ℝ) (keep : Bool) (hv : |v| ≤ 1) (hc : c ≤ p) (h : 0 ≤ c) :
    v*c ≤ (if keep then v*p else 0) + (p-c) + (if keep then 0 else c) := by
  rw [abs_le] at hv
  cases keep
  · simp
    nlinarith only [hc, mul_le_mul_of_nonneg_right hv.2 h]
  · simp
    nlinarith only [mul_le_mul_of_nonneg_right hv.1 (sub_nonneg.mpr hc)]

/-- Aggregate over products and positive uncovered fibers.
The two charges are proportional to product mass and selector reference mass. -/
theorem aggregate {I : Type*} (s : Finset I) (b m l loss : I → ℝ)
    (d signal a z r : ℝ) (ha : 0 ≤ a) (hz : 0 ≤ z)
    (hm : ∑ i ∈ s, m i ≤ 1) (hl : ∑ i ∈ s, l i ≤ r)
    (hd : ∑ i ∈ s, loss i ≤ d)
    (ht : signal ≤ d + ∑ i ∈ s, b i)
    (h : ∀ i ∈ s, b i ≤ loss i + a*m i + z*l i) :
    signal ≤ 2*d + a + z*r := by
  have hb := sum_le_sum h
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum] at hb
  linarith only [ht, hb, hd, mul_le_mul_of_nonneg_left hm ha,
    mul_le_mul_of_nonneg_left hl hz]

#print axioms thin
#print axioms localBound
#print axioms aggregate
end TreeMenuCheck
