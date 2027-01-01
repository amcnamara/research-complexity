import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Fintype.Powerset

/-!
The linear and finite counting steps for the contact charge.
The geometric hypotheses and existence of separating row bases are external.
-/
namespace MicroContact

open Module LinearMap

section
variable {𝕜 E V W : Type*} [Field 𝕜]
variable [AddCommGroup E] [Module 𝕜 E] [FiniteDimensional 𝕜 E]
variable [AddCommGroup V] [Module 𝕜 V]
variable [AddCommGroup W] [Module 𝕜 W]

/-- Rank-nullity on a subspace, with the intersection in the original space. -/
theorem restrictedRank (P : E →ₗ[𝕜] V) (L : Submodule 𝕜 E) :
    finrank 𝕜 (range (P.domRestrict L)) + finrank 𝕜 ↥(L ⊓ ker P) = finrank 𝕜 L := by
  have h := (P.domRestrict L).finrank_range_add_finrank_ker
  rw [← Submodule.finrank_map_subtype_eq L (ker (P.domRestrict L)),
      ker_domRestrict, Submodule.map_comap_subtype] at h
  exact h

/-- P projects chosen column differences, T records the charged row differences. -/
theorem splitRank (P : E →ₗ[𝕜] V) (T : E →ₗ[𝕜] W) :
    finrank 𝕜 (range T) + finrank 𝕜 (range (P.domRestrict (ker T))) =
    finrank 𝕜 (range P) + finrank 𝕜 (range (T.domRestrict (ker P))) := by
  have h := restrictedRank P (ker T)
  rw [inf_comm] at h
  have := restrictedRank T (ker P)
  have hP := P.finrank_range_add_finrank_ker
  have hT := T.finrank_range_add_finrank_ker
  omega

/-- An exposed trace spanning all but K visible dimensions limits the row rank
    in excess of the rank already charged on hidden directions. -/
theorem lowHiddenRank (P : E →ₗ[𝕜] V) (T : E →ₗ[𝕜] W) (D K s : ℕ)
    (hP : finrank 𝕜 (range P) ≤ D)
    (hV : D ≤ finrank 𝕜 (range (P.domRestrict (ker T))) + K)
    (hS : finrank 𝕜 (range (T.domRestrict (ker P))) ≤ s) :
    finrank 𝕜 (range T) ≤ K + s := by
  have := splitRank P T
  omega
end

open Finset

/-- Distinct exceptional contacts admit distinct small row subsets. -/
theorem exceptionCount {ι ρ : Type*} [DecidableEq ρ] (tests : Finset ι)
    (rows : Finset ρ) (label : ι → Finset ρ) (r : ℕ)
    (hsub : ∀ i ∈ tests, label i ⊆ rows)
    (hsize : ∀ i ∈ tests, (label i).card ≤ r)
    (hinj : Set.InjOn label ↑tests) :
    tests.card ≤ ∑ j ∈ Finset.range (r+1), rows.card.choose j := by
  let codes := (Finset.range (r+1)).biUnion (fun j => rows.powersetCard j)
  have hm : ∀ i ∈ tests, label i ∈ codes := by
    intro i hi
    exact mem_biUnion.mpr ⟨(label i).card,
      mem_range.mpr (Nat.lt_succ_of_le (hsize i hi)),
      mem_powersetCard.mpr ⟨hsub i hi, rfl⟩⟩
  apply (card_le_card_of_injOn label hm hinj).trans
  unfold codes
  apply card_biUnion_le.trans
  simp only [card_powersetCard, le_refl]

/-- The side witnessing a low charge may depend on the contact. -/
theorem jointExceptions {ι α β : Type*} [DecidableEq ι] [DecidableEq α] [DecidableEq β]
    (badQ badR : Finset ι) (Q : Finset α) (R : Finset β)
    (q : ι → Finset α) (p : ι → Finset β) (u v : ℕ)
    (hsQ : ∀ i ∈ badQ, q i ⊆ Q) (hsR : ∀ i ∈ badR, p i ⊆ R)
    (hrQ : ∀ i ∈ badQ, (q i).card ≤ u) (hrR : ∀ i ∈ badR, (p i).card ≤ v)
    (hiQ : Set.InjOn q ↑badQ) (hiR : Set.InjOn p ↑badR) :
    (badQ ∪ badR).card ≤
      (∑ j ∈ Finset.range (u+1), Q.card.choose j) +
      (∑ j ∈ Finset.range (v+1), R.card.choose j) :=
  (card_union_le _ _).trans (Nat.add_le_add
    (exceptionCount badQ Q q u hsQ hrQ hiQ)
    (exceptionCount badR R p v hsR hrR hiR))

end MicroContact

#print axioms MicroContact.restrictedRank
#print axioms MicroContact.splitRank
#print axioms MicroContact.lowHiddenRank
#print axioms MicroContact.exceptionCount
#print axioms MicroContact.jointExceptions
