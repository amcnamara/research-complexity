import Mathlib.Data.Finset.Card

namespace FrozenReadout
open Finset

variable {V : Type} [DecidableEq V]

/-- Every node is reached at a tip or at one of the indicated input ports.
Repeated and parallel uses need no injectivity assumption. -/
theorem ports (nodes tips binary unary : Finset V) (l r u : V → V)
    (covers : nodes ⊆ tips ∪ binary.image l ∪ binary.image r ∪ unary.image u) :
    nodes.card ≤ tips.card + 2 * binary.card + unary.card := by
  refine (card_le_card covers).trans ?_
  apply (card_union_le _ _).trans
  refine Nat.add_le_add ?_ card_image_le
  apply (card_union_le _ _).trans
  rw [Nat.two_mul, ← Nat.add_assoc]
  refine Nat.add_le_add ?_ card_image_le
  exact (card_union_le _ _).trans (Nat.add_le_add (Nat.le_refl _) card_image_le)

/-- Rooted union of all old cones actually retained for the decoder.
The second port of a guard is a terminal constant, so omitted.
The clean-plain condition only constrains adjacency, never values. -/
theorem missing (raw plain guards hits tips : Finset V) (l r u : V → V)
    (rp : Disjoint raw plain)
    (rg : Disjoint (raw ∪ plain) guards)
    (covers : raw ∪ plain ∪ guards ⊆
      tips ∪ plain.image l ∪ plain.image r ∪ guards.image u)
    (left : ∀ v ∈ plain, l v ∈ plain → v ∈ hits)
    (right : ∀ v ∈ plain, r v ∈ plain → v ∈ hits)
    (fresh surplus essential : ℕ)
    (income : tips.card ≤ fresh + 1)
    (ordinary : guards.card ≤ surplus)
    (sensitive : essential ≤ raw.card) :
    essential ≤ 2 * (fresh + hits.card + 1) + surplus := by
  have all := ports _ _ _ _ _ _ _ covers
  rw [card_union_of_disjoint rg, card_union_of_disjoint rp] at all
  have sub : plain ⊆ tips ∪ hits.image l ∪ hits.image r ∪ guards.image u := by
    intro v hv
    have inAll : v ∈ raw ∪ plain ∪ guards :=
      mem_union_left _ (mem_union_right _ hv)
    have e := covers inAll
    simp only [mem_union, mem_image] at e ⊢
    rcases e with ((ht | ⟨a, ha, rfl⟩) | ⟨a, ha, rfl⟩) | hg
    · exact .inl (.inl (.inl ht))
    · exact .inl (.inl (.inr ⟨a, left a ha hv, rfl⟩))
    · exact .inl (.inr ⟨a, right a ha hv, rfl⟩)
    · exact .inr hg
  have sources := ports _ _ _ _ _ _ _ sub
  omega

#print axioms ports
#print axioms missing
end FrozenReadout
