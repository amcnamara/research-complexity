import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SoftSections
open Finset

/-- No coefficient bound on the affine maps is needed to discard distant cells. -/
theorem far (b bmax R E n : ℝ) (hb : b ≤ bmax) (hE : bmax - E ≤ R)
    (y : ℝ) (h : R + n < y^2) : b - y^2 < E - n := by
  linarith

/-- Variation on one retained cell. -/
theorem box {I : Type} [Fintype I] (x y : I → ℝ) (b c δ B : ℝ)
    (hb : b - c ≤ δ) (hB : 0 ≤ B)
    (bounds : ∀ i, -B ≤ x i ∧ x i ≤ B ∧ -B ≤ y i ∧ y i ≤ B)
    (close : ∀ i, -δ ≤ y i - x i ∧ y i - x i ≤ δ) :
    (b - ∑ i, (x i)^2) - (c - ∑ i, (y i)^2) ≤
      δ + Fintype.card I * (2*B*δ) := by
  have H (i : I) : (y i)^2 - (x i)^2 ≤ 2*B*δ := by
    obtain ⟨h₁,h₂,h₃,h₄⟩ := bounds i
    obtain ⟨h₅,h₆⟩ := close i
    have lo : -2*B ≤ y i + x i := by linarith
    have hi : y i + x i ≤ 2*B := by linarith
    by_cases h : 0 ≤ y i - x i
    · nlinarith [mul_le_mul_of_nonneg_left hi h, mul_le_mul_of_nonneg_right h₆ hB]
    · nlinarith [mul_le_mul_of_nonpos_left lo (le_of_not_ge h),
        mul_le_mul_of_nonneg_right h₅ hB]
  have h := sum_le_sum (s := univ) fun i _ => H i
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul] at h
  linarith

#print axioms far
#print axioms box
end SoftSections
