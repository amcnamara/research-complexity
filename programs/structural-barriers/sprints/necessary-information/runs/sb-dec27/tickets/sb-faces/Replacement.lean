import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The width budget for any subset of occurrences, and integer rounding. -/
namespace FaceReplacement
open Finset

theorem charge {I J : Type} [Fintype I] [Fintype J]
    (T : Finset I) (M : I → J → ℚ) (w : J → ℚ) (u K : ℚ)
    (hw : ∀ j, 0 ≤ w j) (norm : ∑ j, w j = 1)
    (capacity : ∀ j, ∑ i, M i j ≤ K)
    (support : ∀ i, u ≤ ∑ j, M i j * w j) :
    ∑ i ∈ T, ((∑ j, M i j * w j) - u) ≤ K - Fintype.card I * u := by
  have total : ∑ i, ∑ j, M i j * w j ≤ K := by
    rw [sum_comm]
    calc
      _ = ∑ j, (∑ i, M i j) * w j := by simp only [sum_mul]
      _ ≤ ∑ j, K * w j := sum_le_sum fun j _ =>
        mul_le_mul_of_nonneg_right (capacity j) (hw j)
      _ = K := by rw [← mul_sum, norm, mul_one]
  apply le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ T)
    (fun i _ _ => sub_nonneg.mpr (support i)))
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
  linarith

theorem residue {K U : ℤ} {base bound : ℚ}
    (test : (U : ℚ) - 1 - base < bound) :
    U ≤ K ∨ (K : ℚ) - base < bound := by
  rcases le_or_gt U K with h | h
  · exact Or.inl h
  · have h₁ : K + 1 ≤ U := by omega
    have h₂ : (K : ℚ) + 1 ≤ U := by exact_mod_cast h₁
    exact Or.inr (by linarith)

#print axioms charge
#print axioms residue
end FaceReplacement
