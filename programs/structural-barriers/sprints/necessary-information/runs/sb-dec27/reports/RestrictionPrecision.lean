import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Collision bounds for a uniform population split by the first restriction. -/
open Finset
namespace RestrictionPrecision

variable {ι : Type} [Fintype ι]

/-- The index type lists just the occupied first restrictions. The next
restriction separates every two different members of each fiber. -/
theorem collisions (n : ι → ℝ) (T B : ℝ) (hT : 0 < T)
    (hn : ∀ i, 0 < n i) (hB : ∀ i, n i ≤ B)
    (total : ∑ i, n i = T) :
    (∑ i, (n i / T)^2) ≤ B / T ∧
    (∑ i, (n i / T) * (1 / n i)) = (Fintype.card ι : ℝ) / T := by
  constructor
  · calc
      _ ≤ ∑ i, B * n i / T^2 := by
        apply sum_le_sum
        intro i _
        rw [div_pow, sq (n i)]
        exact div_le_div_of_nonneg_right
          (mul_le_mul_of_nonneg_right (hB i) (hn i).le) (sq_nonneg T)
      _ = B / T := by
        simp only [div_eq_mul_inv, ← sum_mul, ← mul_sum, total]
        field_simp
        rw [mul_assoc, sq]
  · calc
      _ = ∑ _ : ι, (1 : ℝ) / T := by
        apply sum_congr rfl
        intro i _
        have h := hn i
        field_simp
        exact mul_comm _ _
      _ = _ := by simp [div_eq_mul_inv]

/-- Normalize an acceptance test within each conditional class. -/
theorem thin (p f e : ℝ) (he : 0 ≤ e) (hs : e ≤ 1/3)
    (hp : 1-e ≤ p) (hf : f ≤ e) :
    0 ≤ (1-e)/p ∧ (1-e)/p ≤ 1 ∧ (1-e)/p * p = 1-e ∧ (1-e)/p * f ≤ e := by
  have pos : 0 < p := by linarith
  have h1 : 0 ≤ (1-e)/p := div_nonneg (by linarith) pos.le
  have h2 : (1-e)/p ≤ 1 := (div_le_one pos).mpr hp
  exact ⟨h1, h2, div_mul_cancel₀ _ pos.ne',
    (mul_le_mul_of_nonneg_left hf h1).trans (mul_le_of_le_one_left he h2)⟩

end RestrictionPrecision
