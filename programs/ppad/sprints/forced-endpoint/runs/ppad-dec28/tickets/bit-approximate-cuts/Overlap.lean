import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Determinant
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Matrix Finset Submodule Module
namespace Overlap
noncomputable section

variable {I : Type} [Fintype I]

/-- Exchange one vector in a determinant-maximizing tuple. -/
lemma maxBasis {V J : Type} [AddCommGroup V] [Module ℝ V] [Fintype J]
    (v : I → V) (e : Basis J ℝ V) (sub : Set.range e ⊆ Set.range v) :
    ∃ b : Basis J ℝ V, Set.range b ⊆ Set.range v ∧
      ∀ i j, |b.repr (v i) j| ≤ 1 := by
  classical
  choose f hf using fun j => sub (Set.mem_range_self j)
  haveI : Nonempty (J → I) := ⟨f⟩
  obtain ⟨s, _, big⟩ := exists_max_image univ (fun a : J → I => |e.det (v ∘ a)|)
    univ_nonempty
  have pos : 0 < |e.det (v ∘ s)| := by
    apply lt_of_lt_of_le _ (big f (mem_univ _))
    have h : v ∘ f = e := funext hf
    rw [h, e.det_self, abs_one]
    exact zero_lt_one
  obtain ⟨li, sp⟩ := (is_basis_iff_det (v := v ∘ s) e).mpr
    (isUnit_iff_ne_zero.mpr (abs_pos.mp pos))
  let b := Basis.mk li sp.ge
  refine ⟨b, ?_, ?_⟩
  · rintro y ⟨j, rfl⟩
    exact ⟨s j, by simp [b]⟩
  intro i j
  have linear := LinearMap.congr_fun (e.det_smul_mk_coord_eq_det_update li sp.ge j) (v i)
  have swap : e.det (v ∘ s) * b.repr (v i) j =
      e.det (v ∘ Function.update s j i) := by
    rw [Function.comp_update]
    simpa only [b, LinearMap.smul_apply, smul_eq_mul, Basis.coord_apply,
      MultilinearMap.toLinearMap_apply] using linear
  apply le_of_mul_le_mul_left _ pos
  rw [← abs_mul, swap, mul_one]
  exact big _ (mem_univ _)

/-- Absolute diagonal sum of a matrix with absolute column sums at most one. -/
theorem diagonalBound (A : Matrix I I ℝ) (h : ∀ j, ∑ i, |A i j| ≤ 1) :
    ∑ i, |A i i| ≤ (A.rank : ℝ) := by
  classical
  let V : Submodule ℝ (I → ℝ) := span ℝ (Set.range A.col)
  let v : I → V := fun i => ⟨A.col i, subset_span (Set.mem_range_self i)⟩
  have covers : ⊤ ≤ span ℝ (Set.range v) := by
    have eq : map V.subtype (span ℝ (Set.range v)) = V := by
      rw [map_span, ← Set.range_comp]
      rfl
    intro w _
    have hw : (w : I → ℝ) ∈ map V.subtype (span ℝ (Set.range v)) := by
      rw [eq]
      exact w.property
    obtain ⟨u, hu, huw⟩ := hw
    exact (show u = w from Subtype.ext huw) ▸ hu
  let e := Basis.ofSpan covers
  letI := FiniteDimensional.fintypeBasisIndex e
  obtain ⟨b, sub, coeff⟩ := maxBasis v e (Basis.ofSpan_subset covers)
  have col (j) : ∑ i, |(b j).val i| ≤ 1 := by
    obtain ⟨k, hk⟩ := sub (Set.mem_range_self j)
    rw [← hk]
    exact h k
  have entry (i) : |A i i| ≤ ∑ j, |(b j).val i| := by
    have rep := congrArg (fun w : V => w.val i) (b.sum_repr (v i))
    have expansion : (∑ j, b.repr (v i) j * (b j).val i) = A i i := by
      simpa only [Submodule.coe_sum, Submodule.coe_smul_of_tower, Finset.sum_apply,
        Pi.smul_apply, smul_eq_mul] using rep
    rw [← expansion]
    refine (abs_sum_le_sum_abs ..).trans (sum_le_sum fun j _ => ?_)
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (coeff i j)
  calc
    _ ≤ ∑ i, ∑ j, |(b j).val i| := sum_le_sum fun i _ => entry i
    _ = ∑ j, ∑ i, |(b j).val i| := sum_comm
    _ ≤ ∑ _j, (1 : ℝ) := sum_le_sum fun j _ => col j
    _ = _ := by
      rw [rank_eq_finrank_span_cols, finrank_eq_card_basis b]
      simp

#print axioms maxBasis
#print axioms diagonalBound

def colMass (A : Matrix I I ℝ) (j : I) : ℝ := ∑ i, |A i j|

lemma massNonneg (A : Matrix I I ℝ) (j : I) : 0 ≤ colMass A j :=
  sum_nonneg fun _ _ => abs_nonneg _

lemma massDiag (A : Matrix I I ℝ) (j : I) : |A j j| ≤ colMass A j :=
  single_le_sum (f := fun i => |A i j|) (fun _ _ => abs_nonneg _) (mem_univ _)

/-- Ky Fan–Hoffman with normalization by absolute column sums. -/
theorem normalized (A : Matrix I I ℝ) :
    ∑ i, |A i i| / colMass A i ≤ (A.rank : ℝ) := by
  classical
  let B := A * diagonal (fun i => (colMass A i)⁻¹)
  have hb (i j) : |B i j| = |A i j| / colMass A j := by
    simp only [B, mul_diagonal, abs_mul, abs_inv, abs_of_nonneg (massNonneg A j), div_eq_mul_inv]
  have h (j) : ∑ i, |B i j| ≤ 1 := by
    simp only [hb, div_eq_mul_inv, ← sum_mul]
    rw [← div_eq_mul_inv]
    exact div_le_one_of_le₀ le_rfl (massNonneg A j)
  have bound := diagonalBound B h
  simp only [hb] at bound
  exact bound.trans (Nat.cast_le.mpr (rank_mul_le_left _ _))

/-- Weighted overlap with uniform diagonal cells, with arbitrary signed input. -/
theorem overlap (A : Matrix I I ℝ) (u : ℝ) (hu : 0 ≤ u)
    (t : I → ℝ) (ht : ∀ i, 0 ≤ t i) (hs : ∀ i, t i ≤ u)
    (ha : ∀ i, t i ≤ |A i i|) :
    (∑ i, t i)^2 ≤ (∑ i, colMass A i) * (u * A.rank) := by
  let g i := (t i)^2 / colMass A i
  have gn (i) : 0 ≤ g i := div_nonneg (sq_nonneg _) (massNonneg A i)
  have prod (i) : (t i)^2 = colMass A i * g i := by
    unfold g
    by_cases h : colMass A i = 0
    · have tz := le_antisymm (((ha i).trans (massDiag A i)).trans_eq h) (ht i)
      simp [tz, h]
    exact (mul_div_cancel₀ _ h).symm
  have bound : ∑ i, g i ≤ u * A.rank := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (normalized A) hu)
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    rw [← mul_div_assoc]
    unfold g
    rw [sq]
    exact div_le_div_of_nonneg_right (mul_le_mul (hs i) (ha i) (ht i) hu) (massNonneg A i)
  exact (sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (fun i _ => massNonneg A i)
    (fun i _ => gn i) (fun i _ => prod i)).trans
    (mul_le_mul_of_nonneg_left bound (sum_nonneg fun i _ => massNonneg A i))

#print axioms normalized
#print axioms overlap

/-- Combine unnormalized strata without dividing by the output mass of
    empty strata. A price can be the target mass per cell times the rank. -/
theorem combine {S : Type} [Fintype S] (t m price : S → ℝ)
    (hm : ∀ s, 0 ≤ m s) (hp : ∀ s, 0 ≤ price s)
    (b : ∀ s, t s ^ 2 ≤ m s * price s) :
    (∑ s, t s)^2 ≤ (∑ s, m s) * ∑ s, price s := by
  let g s := t s ^ 2 / m s
  have hn (s) : 0 ≤ g s := div_nonneg (sq_nonneg _) (hm s)
  have hz (s) (h : m s = 0) : t s ^ 2 = 0 := by
    have h' := b s
    rw [h, zero_mul] at h'
    exact h'.antisymm (sq_nonneg _)
  have he (s) : t s ^ 2 = m s * g s := by
    by_cases h : m s = 0
    · rw [hz s h, h, zero_mul]
    exact (mul_div_cancel₀ _ h).symm
  have le (s) : g s ≤ price s := by
    rcases (hm s).eq_or_lt with h | h
    · simpa only [g, ← h, div_zero] using hp s
    exact (div_le_iff₀ h).mpr ((b s).trans_eq (mul_comm _ _))
  exact (sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (fun s _ => hm s)
    (fun s _ => hn s) (fun s _ => he s)).trans
    (mul_le_mul_of_nonneg_left (sum_le_sum fun s _ => le s)
      (sum_nonneg fun s _ => hm s))

#print axioms combine

end
end Overlap
