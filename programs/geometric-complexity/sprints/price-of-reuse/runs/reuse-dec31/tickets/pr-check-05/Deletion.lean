import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Data.Real.Basic

/-! Independent check of the deletion claim. Rows are physical positions.
The matrix H has the cumulative prices down its columns. -/
namespace ReuseCheck
open Matrix Finset
variable {m k : ℕ} {Row : Type*} [DecidableEq Row] [Fintype Row]

/-- Deleting arbitrary physical rows leaves rank m. Only the payments on
the distinguished rows are specified. The normalizing denominator is
absorbed into the nonzero column scale. -/
theorem rank_after_deletion
    (A : Matrix Row (Fin m) ℝ) (good erased : Finset Row)
    (size : good.card = m + k) (budget : erased.card ≤ k)
    (node mean : Row → ℝ) (basisScale colScale : Fin m → ℝ)
    (H : Matrix (Fin m) (Fin m) ℝ)
    (hn : Set.InjOn node ↑good) (hw : ∀ i ∈ good, mean i ≠ 0)
    (hb : ∀ i, basisScale i ≠ 0) (hc : ∀ j, colScale j ≠ 0)
    (ht : H.BlockTriangular id) (hd : ∀ j, H j j = 1)
    (pay : ∀ i ∈ good, ∀ j, A i j =
      mean i * (∑ q : Fin m, node i ^ q.val * basisScale q * H q j) * colScale j) :
    (A.submatrix (fun i : ↥(univ \ erased) => i.val) id).rank = m := by
  have hcard : Fintype.card (Fin m) ≤ Fintype.card ↥(good \ erased) := by
    rw [Fintype.card_fin, Fintype.card_coe]
    have := Finset.le_card_sdiff erased good
    omega
  obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le hcard
  let idx : Fin m → Row := fun i => (e i).val
  have mem (i : Fin m) : idx i ∈ good := (mem_sdiff.mp (e i).property).1
  have nodes : Function.Injective (node ∘ idx) := by
    intro i j h
    exact e.injective (Subtype.ext (hn (mem i) (mem j) h))
  have factor : A.submatrix idx id =
      diagonal (mean ∘ idx) *
      ((vandermonde (node ∘ idx) * diagonal basisScale) * H) *
      diagonal colScale := by
    ext i j
    rw [submatrix_apply, pay _ (mem i), mul_diagonal, diagonal_mul, mul_apply]
    simp only [id, mul_diagonal, vandermonde_apply, Function.comp_apply]
  have unit : IsUnit (A.submatrix idx id) := by
    rw [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero, factor]
    simp only [det_mul, det_diagonal, det_of_upperTriangular ht, hd, prod_const_one, mul_one]
    exact mul_ne_zero (mul_ne_zero (prod_ne_zero_iff.mpr fun i _ => hw _ (mem i))
      (mul_ne_zero (det_vandermonde_ne_zero_iff.mpr nodes)
        (prod_ne_zero_iff.mpr fun q _ => hb q))) (prod_ne_zero_iff.mpr fun j _ => hc j)
  let S := ↥(univ \ erased)
  let P := A.submatrix (fun i : S => i.val) id
  let pick : Fin m → S := fun i =>
    ⟨idx i, mem_sdiff.mpr ⟨mem_univ _, (mem_sdiff.mp (e i).property).2⟩⟩
  let E := (1 : Matrix S S ℝ).submatrix pick (Equiv.refl S)
  have sub : E * P = A.submatrix idx id := by
    unfold E
    rw [one_submatrix_mul]
    rfl
  have lower := rank_mul_le_right E P
  rw [sub, rank_of_isUnit _ unit, Fintype.card_fin] at lower
  exact le_antisymm (P.rank_le_card_width.trans (Fintype.card_fin m).le) lower

#print axioms rank_after_deletion
end ReuseCheck
