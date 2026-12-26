import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Adversarial
open Finset
variable {E : Type} [DecidableEq E]

def survives (family : Finset (Finset E)) (X erased : Finset E) :=
  family.filter (fun S => S \ erased ⊆ X)

def keep (family : Finset (Finset E)) (X erased : Finset E) :=
  erased ∩ (survives family X erased).biUnion id

/-- The number of zero rails left to compile is measured by one union
    of conflicts, even when every nonerased edge is already public. -/
theorem unionIdentity (family : Finset (Finset E)) (X erased : Finset E) :
    keep family X erased \ X =
      (survives family X erased).biUnion (fun S => S \ X) := by
  ext i
  constructor
  · intro h
    obtain ⟨hi, miss⟩ := mem_sdiff.mp h
    obtain ⟨S, hs, hS⟩ := mem_biUnion.mp (mem_inter.mp hi).2
    exact mem_biUnion.mpr ⟨S, hs, mem_sdiff.mpr ⟨hS, miss⟩⟩
  · intro h
    obtain ⟨S, hs, hS⟩ := mem_biUnion.mp h
    obtain ⟨hmem, miss⟩ := mem_sdiff.mp hS
    have hidden : i ∈ erased := by
      by_contra visible
      exact miss ((mem_filter.mp hs).2 (mem_sdiff.mpr ⟨hmem, visible⟩))
    exact mem_sdiff.mpr ⟨mem_inter.mpr
      ⟨hidden, mem_biUnion.mpr ⟨S, hs, hmem⟩⟩, miss⟩

/-- An actual witness survives every erasure. The other direction of
    soundness uses ordinary containment of the tested subgraph in X. -/
theorem preserve (family : Finset (Finset E)) (X erased S : Finset E)
    (member : S ∈ family) (actual : S ⊆ X) :
    S ⊆ (X \ erased) ∪ (X ∩ keep family X erased) := by
  have valid : S ∈ survives family X erased :=
    mem_filter.mpr ⟨member, sdiff_subset.trans actual⟩
  intro i hi
  by_cases h : i ∈ erased
  · exact mem_union_right _ (mem_inter.mpr ⟨actual hi,
      mem_inter.mpr ⟨h, mem_biUnion.mpr ⟨S, valid, hi⟩⟩⟩)
  · exact mem_union_left _ (mem_sdiff.mpr ⟨actual hi, h⟩)

/-- In a block where a feasible subword removes zero bits, either
    existence flag for a coordinate gives exactly its genuine sign. -/
theorem signs (X B : Finset E) (i : E) (mem : i ∈ B)
    (F : Finset (Finset E)) (existsWord : F.Nonempty)
    (sub : ∀ z ∈ F, z ⊆ X)
    (same : ∀ z ∈ F, (z ∩ B).card = (X ∩ B).card) :
    ((∃ z ∈ F, i ∈ z) ↔ i ∈ X) ∧ ((∃ z ∈ F, i ∉ z) ↔ i ∉ X) := by
  have iffMem : ∀ z ∈ F, i ∈ z ↔ i ∈ X := by
    intro z hz
    have eq : z ∩ B = X ∩ B := eq_of_subset_of_card_le
      (inter_subset_inter (sub z hz) Subset.rfl) (same z hz).ge
    refine ⟨fun h => sub z hz h, ?_⟩
    intro h
    have : i ∈ X ∩ B := mem_inter.mpr ⟨h, mem⟩
    rw [← eq] at this
    exact (mem_inter.mp this).1
  obtain ⟨z, hz⟩ := existsWord
  exact ⟨⟨fun ⟨a, ha, hi⟩ => (iffMem a ha).mp hi,
    fun h => ⟨z, hz, (iffMem z hz).mpr h⟩⟩,
    ⟨fun ⟨a, ha, hi⟩ h => hi ((iffMem a ha).mpr h),
      fun h => ⟨z, hz, fun hi => h ((iffMem z hz).mp hi)⟩⟩⟩

#print axioms unionIdentity
#print axioms preserve
#print axioms signs
end Adversarial
