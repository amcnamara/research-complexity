import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Matrix.ColumnRowPartitioned
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Comparison of design, incidence, and rank bounds for actual payments. -/
open Matrix
namespace PaymentDeletion

/-- The DSW v1 rational certificate is bounded by the direct incidence
count. We assume actual maximum row degree and actual maximum overlap. -/
theorem design_ceiling (M N q k t : ℝ) (hM : 0 < M) (hN : 0 < N)
    (hq : 1 ≤ q) (hk : 1 ≤ k) (ht : 0 ≤ t)
    (overlap : q = 1 ∨ 1 ≤ t) (incidence : N*k ≤ M*q) :
    N / (1 + q*(q-1)*M*t/(N*k^2)) ≤ N*k/q := by
  have hq' : 0 < q := by linarith
  have hk' : 0 < k := by linarith
  have hs : 0 ≤ q - 1 := by linarith
  have hx : q ≤ k + (q-1)*t := by
    rcases overlap with he | he
    · rw [he]; linarith
    · nlinarith [mul_nonneg hs (sub_nonneg.mpr he)]
  have hy : N*k*q ≤ N*k*k + q*(q-1)*M*t := by
    have h1 := mul_le_mul_of_nonneg_left hx (mul_pos hN hk').le
    have h2 := mul_le_mul_of_nonneg_right incidence (mul_nonneg hs ht)
    linarith
  have hd : 0 < 1 + q*(q-1)*M*t/(N*k^2) := by positivity
  rw [div_le_div_iff₀ hd hq']
  field_simp
  rw [le_div_iff₀ (by positivity : 0 < N*k^2)]
  linarith [mul_le_mul_of_nonneg_left hy (mul_pos hN hk').le]

theorem rescale (x a b : ℝ) (ha : 0 < a) :
    x / b = x / a * (a / b) := by
  rw [← mul_div_assoc, div_mul_cancel₀ _ ha.ne']

variable {I J K H T : Type} [Fintype I] [Fintype J] [Fintype K] [Fintype H]

/-- Deleting an arbitrary set of columns costs at most its cardinality. -/
theorem columns (A : Matrix I J ℝ) (B : Matrix I K ℝ) :
    (fromCols A B).rank ≤ Fintype.card J + B.rank := by
  apply le_trans _ (Nat.add_le_add_right A.rank_le_card_width B.rank)
  rw [rank_eq_finrank_span_cols, rank_eq_finrank_span_cols, rank_eq_finrank_span_cols]
  refine le_trans (Submodule.finrank_mono ?_) (Submodule.finrank_add_le_finrank_add_finrank _ _)
  rw [← Submodule.span_union]
  apply Submodule.span_mono
  rintro _ ⟨j | k, rfl⟩
  · exact Or.inl ⟨j, rfl⟩
  · exact Or.inr ⟨k, rfl⟩

/-- H indexes the named recipients. J indexes probes outside the tested
source set. B is the exact residual, including any tiny entries. U is any
further linear map on the physical rows. -/
theorem cut_residual (A : Matrix (H ⊕ I) J ℝ) (C : Matrix H K ℝ)
    (B : Matrix I K ℝ) (U : Matrix T (H ⊕ I) ℝ) :
    (U * fromCols A (fromRows C B)).rank ≤ Fintype.card J + (Fintype.card H + B.rank) := by
  refine (rank_mul_le_right _ _).trans ((columns _ _).trans (Nat.add_le_add_left ?_ _))
  rw [← rank_transpose, transpose_fromRows, ← rank_transpose B]
  exact columns _ _

#print axioms design_ceiling
#print axioms rescale
#print axioms columns
#print axioms cut_residual
end PaymentDeletion
