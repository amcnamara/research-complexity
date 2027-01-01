import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

/- Direction space at a fixed mask. The index type lists all physical pairs.
   A is the set of pairs inside the mask. -/
namespace FacetReview
open Module LinearMap Finset

variable {E : Type*} [Fintype E] [DecidableEq E]

noncomputable def reading (A : Finset E) : (E → ℝ) →ₗ[ℝ] ℝ where
  toFun v := ∑ i ∈ A, v i
  map_add' x y := by simp [sum_add_distrib]
  map_smul' c x := by simp [mul_sum]

/-- T is the direction space of the exposed face. For each inside pair,
    l and r are the scaled stars at its endpoints. The singletons and the
    pair for the 01 word give the three membership hypotheses.
    The outside hypotheses use only 00 words. -/
theorem tiedSpace (A : Finset E) (T : Submodule ℝ (E → ℝ)) (u : E → ℝ)
    (flat : ∀ v ∈ T, ∑ i ∈ A, v i = 0)
    (outside : ∀ i ∉ A, (Pi.single i (1 : ℝ)) ∈ T)
    (inside : ∀ i ∈ A, ∃ l r : E → ℝ, u - l ∈ T ∧ u - r ∈ T ∧
        u - l - r + Pi.single i (1 : ℝ) ∈ T) :
    T = ker (reading A) := by
  refine le_antisymm (fun v hv => flat v hv) ?_
  intro v hv
  change ∑ i ∈ A, v i = 0 at hv
  have gen (i : E) : Pi.single i (1 : ℝ) - (if i ∈ A then u else 0) ∈ T := by
    split
    · next hi =>
      obtain ⟨l, r, hl, hr, hp⟩ := inside i hi
      have h := T.sub_mem (T.sub_mem hp hl) hr
      convert h using 1
      abel
    · next hi => simpa using outside i hi
  have hh := T.sum_mem (t := univ) (fun i _ => T.smul_mem (v i) (gen i))
  have h1 : ∑ i, v i • (Pi.single i (1 : ℝ) : E → ℝ) = v := by
    ext j
    simp [Finset.sum_apply, Pi.single_apply, mul_ite]
  have h2 : ∑ i, v i • (if i ∈ A then u else 0) = 0 := by
    simp only [smul_ite, smul_zero, sum_ite_mem, univ_inter, ← sum_smul, hv, zero_smul]
  simp only [smul_sub, sum_sub_distrib, h1, h2, sub_zero] at hh
  exact hh

/-- Nonempty masks have a nonzero reading, so its kernel is a hyperplane. -/
theorem facetDimension (A : Finset E) (hne : A.Nonempty) :
    finrank ℝ (ker (reading A)) + 1 = Fintype.card E := by
  obtain ⟨j, hj⟩ := hne
  have hr : LinearMap.range (reading A) = ⊤ := by
    apply range_eq_top.mpr
    intro c
    refine ⟨Pi.single j c, ?_⟩
    change ∑ i ∈ A, (Pi.single j c : E → ℝ) i = c
    simp [Pi.single_apply, hj]
  have h := (reading A).finrank_range_add_finrank_ker
  rw [hr, finrank_top, finrank_self, finrank_pi, add_comm] at h
  exact h

#print axioms tiedSpace
#print axioms facetDimension

end FacetReview
