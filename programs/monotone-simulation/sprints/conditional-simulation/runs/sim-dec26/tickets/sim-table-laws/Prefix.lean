import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.EquivFin
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Data.Finset.Powerset

namespace TableLaws
open Finset

variable {α : Type} [Fintype α] [DecidableEq α]

/-- Transport one target of the prefix to any other target of the same size. -/
theorem transport (s t : Finset α) (h : s.card = t.card) :
    ∃ e : Equiv.Perm α, s.image e = t := by
  have he : Fintype.card {a // a ∈ s} = Fintype.card {a // a ∈ t} := by simpa
  have hc : Fintype.card {a // a ∉ s} = Fintype.card {a // a ∉ t} := by
    rw [Fintype.card_subtype_compl, Fintype.card_subtype_compl, he]
  let f := Fintype.equivOfCardEq he
  let g := Fintype.equivOfCardEq hc
  let e := (Equiv.sumCompl (· ∈ s)).symm.trans
    ((Equiv.sumCongr f g).trans (Equiv.sumCompl (· ∈ t)))
  refine ⟨e, eq_of_subset_of_card_le ?_ ?_⟩
  · intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    have hx' : e x = (f ⟨x,hx⟩).val := by
      simp [e, Equiv.sumCompl, hx]
    rw [hx']
    exact (f ⟨x,hx⟩).property
  · rw [card_image_of_injective _ e.injective, h]

/-- For a uniform ordering, the number of seeds realizing a specified
    set of hits depends only on the set's cardinality. Apply again with
    the shorter prefix of live zeros or high-group marks. -/
theorem uniform (init s t : Finset α) (h : s.card = t.card) :
    Fintype.card {p : Equiv.Perm α // init.image p = s} =
      Fintype.card {p : Equiv.Perm α // init.image p = t} := by
  obtain ⟨e, he⟩ := transport s t h
  let relabel : Equiv.Perm (Equiv.Perm α) :=
    { toFun := fun p => p.trans e
      invFun := fun p => p.trans e.symm
      left_inv := by intro p; ext; simp
      right_inv := by intro p; ext; simp }
  apply Fintype.card_congr
  apply Equiv.subtypeEquiv relabel
  intro p
  change init.image p = s ↔ init.image (e ∘ p) = t
  rw [← image_image, ← he, image_inj e.injective]

omit [Fintype α] in
/-- The two marginals can use the same order. -/
theorem coupled (slots hits : Finset α) (p : Equiv.Perm α) (h : slots ⊆ hits) :
    (slots.image p).card = slots.card ∧ (hits.image p).card = hits.card ∧
    slots.image p ⊆ hits.image p :=
  ⟨card_image_of_injective _ p.injective, card_image_of_injective _ p.injective,
   image_mono p h⟩

#print axioms transport
#print axioms uniform
#print axioms coupled
end TableLaws
