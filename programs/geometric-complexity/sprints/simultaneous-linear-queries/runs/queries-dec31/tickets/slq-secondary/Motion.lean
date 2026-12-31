import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! The common count (9) for lifted edge directions.
    The ambient space is the span of the changes, and all readings are
    already restricted to it. The geometric input is a subspace per face
    and the two incidence properties in motion.md. -/

namespace RegisterMotion
open Module Finset

variable {E : Type} [AddCommGroup E] [Module ℝ E]

/-- The code is a subset of the original, marked readings. -/
theorem code (S : Finset (Dual ℝ E)) :
    ∃ T ⊆ S, Submodule.span ℝ (T : Set (Dual ℝ E)) = Submodule.span ℝ (S : Set (Dual ℝ E)) ∧
      T.card = finrank ℝ (Submodule.span ℝ (S : Set (Dual ℝ E))) := by
  classical
  obtain ⟨t, sub, sp, li⟩ := exists_linearIndependent ℝ (S : Set (Dual ℝ E))
  have ht := S.finite_toSet.subset sub
  have indep : LinearIndepOn ℝ id (ht.toFinset : Set (Dual ℝ E)) := by
    rw [ht.coe_toFinset]
    exact li
  refine ⟨ht.toFinset, ?_, ?_, ?_⟩
  · intro x hx
    exact sub (ht.mem_toFinset.mp hx)
  · rw [ht.coe_toFinset, sp]
  · rw [← finrank_span_finset_eq_card indep, ht.coe_toFinset, sp]

variable [FiniteDimensional ℝ E]

/-- No uniform choice of lifts per edge is needed. Distinct faces
    with the same number of base vertices cannot properly contain
    one another, so the second incidence property yields separation. -/
theorem count {ι : Type} [Fintype ι]
    (J : Finset (Dual ℝ E)) (mark : ι → Finset (Dual ℝ E))
    (hits : ι → Submodule ℝ E) (B : ℕ)
    (rank : ∀ i, B ≤ finrank ℝ (hits i))
    (within : ∀ i, mark i ⊆ J)
    (zero : ∀ i, ∀ φ ∈ mark i, ∀ x ∈ hits i, φ x = 0)
    (separate : ∀ i j, (∀ φ ∈ mark j, ∀ x ∈ hits i, φ x = 0) → i = j) :
    Fintype.card ι ≤ ∑ j ∈ range (finrank ℝ E - B + 1), J.card.choose j := by
  classical
  have ann (i : ι) :
      Submodule.span ℝ (mark i : Set (Dual ℝ E)) ≤ (hits i).dualAnnihilator := by
    apply Submodule.span_le.mpr
    exact fun φ h => (Submodule.mem_dualAnnihilator φ).mpr (zero i φ h)
  choose C sub sp dim using fun i => code (mark i)
  have size (i : ι) : (C i).card ≤ finrank ℝ E - B := by
    have h := Submodule.finrank_mono (ann i)
    rw [← dim i] at h
    have h' := Subspace.finrank_add_finrank_dualAnnihilator_eq (hits i)
    have hr := rank i
    omega
  have inj : Function.Injective C := by
    intro i j eq
    apply separate i j
    intro φ h
    apply (Submodule.mem_dualAnnihilator φ).mp
    apply ann i
    rw [← sp i, eq, sp j]
    exact Submodule.subset_span h
  let U := range (finrank ℝ E - B + 1)
  have member : ∀ i ∈ (univ : Finset ι), C i ∈ U.biUnion (fun j => powersetCard j J) := by
    intro i _
    apply mem_biUnion.mpr
    exact ⟨(C i).card, mem_range.mpr (Nat.lt_succ_of_le (size i)),
      mem_powersetCard.mpr ⟨(sub i).trans (within i), rfl⟩⟩
  have h := (card_le_card_of_injOn C member inj.injOn).trans card_biUnion_le
  simpa only [U, card_univ, card_powersetCard] using h

/-- The lost rank is charged in the kernel of the displayed map. -/
theorem cap {Y : Type} [AddCommGroup Y] [Module ℝ Y] (A : E →ₗ[ℝ] Y)
    (B D : ℕ) (image : finrank ℝ (LinearMap.range A) ≤ B + D) :
    finrank ℝ E - B ≤ finrank ℝ (LinearMap.ker A) + D := by
  have eq := A.finrank_range_add_finrank_ker
  omega

#print axioms code
#print axioms count
#print axioms cap

end RegisterMotion
