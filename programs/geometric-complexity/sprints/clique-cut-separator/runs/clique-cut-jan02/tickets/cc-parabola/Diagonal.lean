import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card

namespace Crossing
open Finset Module

/- Each orientation of the active matching chooses A on the left and its
   complement on the right. In a fixed layer two distinct orientations give
   a hit after crossing the left of one with the right of the other. -/
theorem hit {V : Type} (A B : Finset V) (layer : A.card = B.card) (diff : A ≠ B) :
    ∃ v ∈ A, v ∉ B := by
  by_contra! h
  exact diff (eq_of_subset_of_card_le (fun _ hv => h _ hv) layer.ge)

/- Encode a residual of rank at most r by left vectors and right linear
   functionals in a space of dimension r. Only the active matching varies.
   Assume the residual vanishes whenever a crossing pair is fully selected. -/
theorem diagonal {V : Type} {r k : ℕ} (family : Finset (Finset V))
    (layer : ∀ A ∈ family, A.card = k)
    (left : Finset V → Fin r → ℝ)
    (right : Finset V → (Fin r → ℝ) →ₗ[ℝ] ℝ)
    (zero : ∀ A ∈ family, ∀ B ∈ family, (∃ v ∈ A, v ∉ B) →
      right B (left A) = 0) :
    (family.filter fun A => right A (left A) ≠ 0).card ≤ r := by
  classical
  let f := family.filter fun A => right A (left A) ≠ 0
  let w : ↥f → Fin r → ℝ := fun A => left A.val
  have live (A : ↥f) := mem_filter.mp A.property
  have ind : LinearIndependent ℝ w := by
    rw [Fintype.linearIndependent_iff]
    intro a h A
    have off (B : ↥f) (_ : B ∈ univ) (hne : B ≠ A) :
        a B * right A.val (w B) = 0 := by
      have hb := (live B).1
      have ha := (live A).1
      have diff : B.val ≠ A.val := fun he => hne (Subtype.ext he)
      have meet := hit B.val A.val ((layer _ hb).trans (layer _ ha).symm) diff
      exact mul_eq_zero_of_right _ (zero _ hb _ ha meet)
    have eval : ∑ B, a B * right A.val (w B) = 0 := by
      simpa only [map_sum, map_smul, smul_eq_mul, map_zero] using congrArg (right A.val) h
    rw [sum_eq_single A off (by simp)] at eval
    exact (mul_eq_zero.mp eval).resolve_right (live A).2
  simpa only [Fintype.card_coe, finrank_pi, Fintype.card_fin] using
    ind.fintype_card_le_finrank

#print axioms hit
#print axioms diagonal
end Crossing
