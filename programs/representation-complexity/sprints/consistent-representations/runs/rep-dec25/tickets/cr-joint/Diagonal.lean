import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.IntervalCases

namespace Diagonal
open Matrix Submodule Module

/-- The odd cofactor used in the isolation argument cannot be a square. -/
theorem nonsquare (d e x : ℕ) (hd : d = 3 ∨ d = 5) (he : 3 ≤ e) :
    2^e + 1 ≠ d * (x*x) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le he
  intro h
  rw [pow_add] at h
  have hc : d * (x*x) % 8 = 1 := by omega
  rw [Nat.mul_mod, Nat.mul_mod x x] at hc
  have hb : x % 8 < 8 := Nat.mod_lt _ (by decide)
  rcases hd with rfl | rfl <;> interval_cases x % 8 <;> contradiction

variable {ι K : Type} [Fintype ι] [Field K]

theorem sub_le (A B : Matrix ι ι K) : (A - B).rank ≤ A.rank + B.rank := by
  let X := span K (Set.range A.col)
  let Y := span K (Set.range B.col)
  have h : span K (Set.range (A - B).col) ≤ X ⊔ Y := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    have ha : A.col i ∈ X := subset_span (Set.mem_range_self i)
    have hb : B.col i ∈ Y := subset_span (Set.mem_range_self i)
    exact sub_mem (show A.col i ∈ X ⊔ Y from (le_sup_left : X ≤ X ⊔ Y) ha)
      (show B.col i ∈ X ⊔ Y from (le_sup_right : Y ≤ X ⊔ Y) hb)
  simp only [rank_eq_finrank_span_cols]
  exact (finrank_mono h).trans (finrank_add_le_finrank_add_finrank X Y)

/-- A rank-preserving conjugate that changes just the diagonal entries
    bounds twice the signed rank from below by the order. -/
theorem half (A B : Matrix ι ι K) (same : B.rank = A.rank)
    (off : ∀ i j, i ≠ j → A i j = B i j) (diag : ∀ i, A i i ≠ B i i) :
    Fintype.card ι ≤ A.rank + A.rank := by
  classical
  have hd : A - B = diagonal (fun i => A i i - B i i) := by
    ext i j
    by_cases h : i = j
    · simp [h]
    · simp [h, off i j h]
  have h := sub_le A B
  rw [hd, rank_diagonal, same] at h
  exact le_trans (Fintype.card_le_of_injective
    (fun i => (⟨i, sub_ne_zero.mpr (diag i)⟩ : {i // A i i - B i i ≠ 0}))
    (by intro i j eq; exact congrArg Subtype.val eq)) h

#print axioms nonsquare
#print axioms half
end Diagonal
