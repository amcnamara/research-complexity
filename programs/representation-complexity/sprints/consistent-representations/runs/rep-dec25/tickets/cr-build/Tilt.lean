import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

/-! Algebra used when multiplying the squared norm by a positive two-term tensor. -/
open Matrix

namespace PairedTilt

theorem norm_pairs {α : Type} [Fintype α] (u v : α → ℝ) (s : ℝ) :
    (∑ j, ((u j - s * v j)^2 + (v j + s * u j)^2)) =
      (1 + s^2) * ∑ j, (u j^2 + v j^2) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

variable {ι κ : Type} [Fintype ι] [Fintype κ]

omit [Fintype ι] in
private theorem subadd (A B : Matrix ι κ ℝ) :
    (A + B).rank ≤ A.rank + B.rank := by
  rw [Matrix.rank, Matrix.rank, Matrix.rank, mulVecLin_add]
  rw [← Submodule.finrank_sup_add_finrank_inf_eq]
  apply le_trans _ (Nat.le_add_right _ _)
  apply Submodule.finrank_mono
  rintro _ ⟨v, rfl⟩
  exact Submodule.mem_sup.mpr
    ⟨_, LinearMap.mem_range_self _ _, _, LinearMap.mem_range_self _ _, rfl⟩

/-- M flattens the whole vector, with its output coordinate on the column side.
    D applies the row weights, B applies the other weights and the pair rotations. -/
theorem rank_bound (M : Matrix ι κ ℝ) (D : Matrix ι ι ℝ) (B : Matrix κ κ ℝ) :
    (M + D * M * B).rank ≤ 2 * M.rank := by
  rw [two_mul]
  exact (subadd _ _).trans (Nat.add_le_add_left
    ((rank_mul_le_left _ _).trans (rank_mul_le_right _ _)) _)

/-- Rank-one joint row factors force a zero two-by-two determinant of the law. -/
theorem rank_one_test (u : Bool → ℝ) (v : Bool → κ → ℝ)
    (a b c d t : ℝ)
    (h : ∀ i j : Bool, (∑ k, (u i * v j k)^2) =
      1 + t * (if i then a else b) * (if j then c else d)) :
    t * (a - b) * (c - d) = 0 := by
  have g (i j : Bool) :
      1 + t * (if i then a else b) * (if j then c else d) =
        (u i)^2 * ∑ k, v j k ^ 2 := by
    rw [← h, Finset.mul_sum]
    exact Finset.sum_congr rfl (fun k _ => mul_pow _ _ _)
  have e := g true true
  have f := g false false
  have l := g true false
  have r := g false true
  simp only [if_true, Bool.false_eq_true, if_false] at e f l r
  calc
    _ = (1+t*a*c) * (1+t*b*d) - (1+t*a*d) * (1+t*b*c) := by ring
    _ = 0 := by rw [e, f, l, r]; ring

#print axioms rank_one_test
#print axioms norm_pairs
#print axioms rank_bound
end PairedTilt
