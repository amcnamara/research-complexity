import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace CommonPenalty

/-- Gains relative to an available common maximizer. Any penalty that
    is felt has magnitude at least one before weighting. -/
theorem clipped {I : Type} [Fintype I] (w loss : I → ℝ) (r b : ℝ)
    (nonneg : ∀ i, 0 ≤ w i) (gap : ∀ i, loss i = 0 ∨ 1 ≤ loss i)
    (hb : 0 ≤ b) (bound : r ≤ b) :
    max 0 (r - ∑ i, w i * loss i) =
      max 0 (r - ∑ i, min (w i) b * loss i) := by
  classical
  have hl (i : I) : 0 ≤ loss i := by rcases gap i with h|h <;> linarith
  by_cases hit : ∃ i, b < w i ∧ 1 ≤ loss i
  · obtain ⟨i, hi, hi'⟩ := hit
    have lo : b ≤ ∑ j, min (w j) b * loss j := by
      calc
        b ≤ min (w i) b * loss i := by
          rw [min_eq_right hi.le]
          exact le_mul_of_one_le_right hb hi'
        _ ≤ _ := single_le_sum (f := fun j => min (w j) b * loss j)
          (fun j _ => mul_nonneg (le_min (nonneg j) hb) (hl j)) (mem_univ i)
    have hi : b ≤ ∑ j, w j * loss j := lo.trans (sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_right (min_le_left _ _) (hl j))
    rw [max_eq_left (sub_nonpos.mpr (bound.trans hi)),
        max_eq_left (sub_nonpos.mpr (bound.trans lo))]
  · have h (i : I) : min (w i) b * loss i = w i * loss i := by
      rcases gap i with z | pos
      · simp [z]
      · rw [min_eq_left (le_of_not_gt fun gt => hit ⟨i, gt, pos⟩)]
    simp_rw [h]

#print axioms clipped
end CommonPenalty
