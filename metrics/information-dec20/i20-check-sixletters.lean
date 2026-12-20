import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SupportedTilt
open Finset

/-- At density 1/4 the absence to presence odds before tilting are 3:1. -/
theorem inclusion (a b : ℝ) (hb : 0 < b) (ha : 0 ≤ a) (hr : a ≤ 2*b) :
    a / (3*b+a) ≤ 2/5 := by
  rw [div_le_div_iff₀ (by linarith : 0 < 3*b+a) (by norm_num : (0:ℝ) < 5)]
  linarith

/-- The log moment of a positive tilt is at most the tilted mean log. -/
theorem entropy {ι : Type*} (s : Finset ι) (p g : ι → ℝ) (Z : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hg : ∀ i ∈ s, 0 < g i)
    (norm : ∑ i ∈ s, p i = 1)
    (mass : ∑ i ∈ s, p i * g i = Z) (hz : 0 < Z) :
    Z * Real.log Z ≤ ∑ i ∈ s, p i * g i * Real.log (g i) := by
  have h : ∑ i ∈ s, (p i * g i * Real.log Z + p i * g i - p i * Z)
      ≤ ∑ i ∈ s, p i * g i * Real.log (g i) := by
    apply sum_le_sum
    intro i hi
    have hg' := hg i hi
    have q := Real.log_le_sub_one_of_pos (div_pos hz hg')
    rw [Real.log_div hz.ne' hg'.ne'] at q
    have r := mul_le_mul_of_nonneg_left q hg'.le
    rw [mul_sub (g i) (Z / g i), mul_div_cancel₀ _ hg'.ne'] at r
    linarith [mul_le_mul_of_nonneg_left r (hp i hi)]
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, mass, norm] at h
  linarith

#print axioms inclusion
#print axioms entropy
end SupportedTilt
