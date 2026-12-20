import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Shrink

/-- Cost per eigenvalue, including the extra slack in the partition size. -/
theorem budget (x a b C m : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hc : 1 ≤ C) (hm : m ≤ C*(a+b)) :
    min m x ≤ C*(min a x + (1+b)*(x/(1+x))) := by
  have hs : min b x ≤ (1+b)*(x/(1+x)) := by
    rw [← mul_div_assoc, le_div_iff₀ (by linarith : 0 < 1+x)]
    rcases le_total x b with h | h
    · rw [min_eq_right h]
      nlinarith
    · rw [min_eq_left h]
      nlinarith
  have hpart : min m x ≤ C*(min a x + min b x) := by
    have he : x ≤ C*x := by nlinarith
    have hc0 : 0 ≤ C := by linarith
    rcases le_total x a with ha' | ha'
    · rw [min_eq_right ha']
      exact (min_le_right m x).trans (he.trans (mul_le_mul_of_nonneg_left
        (le_add_of_nonneg_right (le_min hb hx)) hc0))
    rw [min_eq_left ha']
    rcases le_total x b with hb' | hb'
    · rw [min_eq_right hb']
      exact (min_le_right m x).trans (he.trans (mul_le_mul_of_nonneg_left
        (le_add_of_nonneg_left ha) hc0))
    rw [min_eq_left hb']
    exact (min_le_left m x).trans hm
  exact hpart.trans (mul_le_mul_of_nonneg_left
    (add_le_add_left hs _) (by linarith))

/-- The Rayleigh test when a small cross term is deleted. -/
theorem repair (n old load : ℝ) (ho : old ≤ 1)
    (hpsd : 0 ≤ old - n/8 + load) : n/8 - 1 ≤ load := by
  linarith

#print axioms budget
#print axioms repair
end Shrink
