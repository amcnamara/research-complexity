import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Hom.Basic

namespace CommonLaws

open Finset

/-- The prescribed sum is not a representation on any proper subcollection.
    This is the step where the relative moment argument uses the full sum. -/
theorem proper {I W : Type*} [AddCommMonoid W] (x : I → W) (F : Finset I)
    (unique : ∀ A ⊆ F, (∑ i ∈ A, x i) = (∑ i ∈ F, x i) → A = F)
    (H : Finset I) (sub : H ⊆ F) (small : H.card < F.card) :
    ∀ B ⊆ H, (∑ i ∈ B, x i) ≠ ∑ i ∈ F, x i := by
  intro B h e
  have eq := unique B (Subset.trans h sub) e
  have le := card_le_card h
  rw [eq] at le
  omega

/-- Large displacement cannot be reversed on a short tie interval without a
    loss in the omitted block. Shared positions cannot be charged for this. -/
theorem omitted {I : Type*} [DecidableEq I] (X Y E : Finset I)
    (k l a : ℕ) (gap : Y.card = X.card + k)
    (pos : a ≤ (X \ E).card + l) (neg : (Y \ E).card < a) :
    k + 1 ≤ ((Y \ X) ∩ E).card + l := by
  have e₁ := card_sdiff_add_card_inter X E
  have e₂ := card_sdiff_add_card_inter Y E
  have e₃ := card_sdiff_add_card_inter (Y ∩ E) X
  have sub : (Y ∩ E) ∩ X ⊆ X ∩ E := by
    intro i h
    exact mem_inter.mpr ⟨(mem_inter.mp h).2, (mem_inter.mp (mem_inter.mp h).1).2⟩
  have sub' : (Y ∩ E) \ X ⊆ (Y \ X) ∩ E := by
    intro i h
    obtain ⟨yn, xn⟩ := mem_sdiff.mp h
    exact mem_inter.mpr ⟨mem_sdiff.mpr ⟨(mem_inter.mp yn).1, xn⟩, (mem_inter.mp yn).2⟩
  have := card_le_card sub
  have le := card_le_card sub'
  omega

/-- Dense low-rank changes as late equations. No restriction on the old support
    besides the original permission predicate. -/
theorem update {X Y T : Type*} [AddCommGroup T] (ok : X → Prop)
    (B : X → T) (D : X → Y) (U : Y → T) (v : T) :
    (∃ x, ok x ∧ B x + U (D x) = v) ↔
      ∃ x y, ok x ∧ B x + U y = v ∧ y = D x := by
  constructor
  · rintro ⟨x, h, e⟩
    exact ⟨x, D x, h, e, rfl⟩
  · rintro ⟨x,y,h,e,rfl⟩
    exact ⟨x,h,e⟩

#print axioms proper
#print axioms omitted
#print axioms update

end CommonLaws
