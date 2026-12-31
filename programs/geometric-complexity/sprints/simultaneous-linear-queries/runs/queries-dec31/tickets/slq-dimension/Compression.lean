import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace CommonList
open Finset Module LinearMap

/-- Maximize excess over k copies of the dimension function. -/
theorem choosePart {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (r : Finset ι → ℕ) (hr : r ∅ = 0) (k : ℕ) :
    ∃ T ⊆ S, k * r T ≤ T.card ∧
      ∀ J ⊆ S \ T, J.card + k * r T ≤ k * r (T ∪ J) := by
  let score := fun T : Finset ι => (T.card : ℤ) - ↑(k * r T)
  obtain ⟨T,hT,hmax⟩ := S.powerset.exists_max_image score
    ⟨∅,mem_powerset.mpr (empty_subset S)⟩
  have hs := mem_powerset.mp hT
  refine ⟨T,hs,?_,?_⟩
  · have h := hmax ∅ (mem_powerset.mpr (empty_subset S))
    simp only [score, card_empty,hr,mul_zero,Nat.cast_zero] at h
    omega
  · intro J hj
    have hd : Disjoint T J := disjoint_of_subset_right hj sdiff_disjoint.symm
    have h := hmax (T ∪ J) (mem_powerset.mpr (union_subset hs
      (hj.trans sdiff_subset)))
    simp only [score,card_union_of_disjoint hd,Nat.cast_add] at h
    omega

variable {F V W M N : Type*} [Field F]
  [AddCommGroup V] [Module F V]
  [AddCommGroup W] [Module F W] [FiniteDimensional F W]
  [AddCommGroup M] [Module F M]
  [AddCommGroup N] [Module F N]

/-- C is one decoder from the target parameters V into the coefficients W
    of the remaining readings. P is an arbitrary linear compression. -/
theorem loss (A : V →ₗ[F] M) (D : W →ₗ[F] M) (P : M →ₗ[F] N)
    (C : V →ₗ[F] W) (h : D.comp C = A) (ha : Function.Injective A) :
    finrank F (ker (P.comp A)) ≤ finrank F (ker (P.comp D)) := by
  let B := (C.comp (ker (P.comp A)).subtype).codRestrict (ker (P.comp D)) (by
    intro v
    have hv := mem_ker.mp v.property
    rw [mem_ker]
    simpa only [comp_apply, Submodule.subtype_apply, ← h] using hv)
  apply LinearMap.finrank_le_finrank_of_injective (f := B)
  intro v w he
  apply Subtype.ext
  apply ha
  exact (congrArg (fun f : V →ₗ[F] M => f v.val) h).symm.trans
    ((congrArg D (show C v.val = C w.val from congrArg Subtype.val he)).trans
    (congrArg (fun f : V →ₗ[F] M => f w.val) h))

/-- A small nullity rules out recovery of an injective target if its
    compressed rank is at most k. -/
theorem excluded [FiniteDimensional F V] (A : V →ₗ[F] M) (D : W →ₗ[F] M) (P : M →ₗ[F] N)
    (C : V →ₗ[F] W) (h : D.comp C = A) (k : ℕ)
    (hr : finrank F (range (P.comp A)) ≤ k)
    (hd : finrank F (ker (P.comp D)) + k < finrank F V) :
    ¬ Function.Injective A := by
  intro ha
  have hker := loss A D P C h ha
  have hsum := (P.comp A).finrank_range_add_finrank_ker
  omega

#print axioms choosePart
#print axioms loss
#print axioms excluded
end CommonList
