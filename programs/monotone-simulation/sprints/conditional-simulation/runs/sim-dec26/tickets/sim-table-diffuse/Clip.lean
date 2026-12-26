import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- A potential for adaptive challenges. z is the normalized discounted
law, w the rescaled and capped law, v any competitor under the same cap. -/
namespace Diffuse
open Finset Real
theorem clippedOne (c a v z : ℝ) (hc : 0 < c) (ha : 0 < a)
    (hv : 0 ≤ v) (vc : v ≤ c) (hz : 0 < z) :
    v * log (z / min c (a*z)) ≤
      z - a⁻¹ * min c (a*z) + (a⁻¹-1) * v := by
  let w := min c (a*z)
  have hw : 0 < w := lt_min hc (mul_pos ha hz)
  have key : (v - w) * (z / w - a⁻¹) ≤ 0 := by
    rcases le_total c (a*z) with h|h
    · have h1 : v - w ≤ 0 := sub_nonpos.mpr (by simpa [w,min_eq_left h])
      have h2 : 0 ≤ z / w - a⁻¹ := by
        apply sub_nonneg.mpr
        rw [← one_div]
        apply (div_le_div_iff₀ ha hw).mpr
        simp only [one_mul, mul_comm z a]
        exact min_le_right _ _
      exact mul_nonpos_of_nonpos_of_nonneg h1 h2
    · have he : z / w = a⁻¹ := by
        rw [show w = a*z from min_eq_right h]
        field_simp
        exact mul_comm _ _
      rw [he, sub_self, mul_zero]
  have h := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos hz hw)) hv
  change v * log (z / w) ≤ z - a⁻¹*w + (a⁻¹-1)*v
  linarith only [key, h, mul_div_cancel₀ z hw.ne']

variable {E : Type} [Fintype E]
theorem clipped (c a : ℝ) (hc : 0 < c) (ha : 0 < a)
    (v z w : E → ℝ)
    (hv : ∀ i, 0 ≤ v i) (vc : ∀ i, v i ≤ c)
    (hz : ∀ i, 0 < z i) (clip : ∀ i, w i = min c (a*z i))
    (v1 : ∑ i, v i = 1) (z1 : ∑ i, z i = 1) (w1 : ∑ i, w i = 1) :
    ∑ i, v i * log (z i / w i) ≤ 0 := by
  calc
    _ ≤ ∑ i, (z i - a⁻¹ * w i + (a⁻¹-1)*v i) := by
      apply sum_le_sum
      intro i _
      rw [clip i]
      exact clippedOne c a (v i) (z i) hc ha (hv i) (vc i) (hz i)
    _ = 0 := by
      rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, v1, w1, z1]
      ring

#print axioms clippedOne
#print axioms clipped
end Diffuse
