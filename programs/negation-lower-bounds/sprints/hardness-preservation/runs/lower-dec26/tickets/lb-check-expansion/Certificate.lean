import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

open Finset
namespace ExpansionCheck

variable {L V E : Type} [DecidableEq L] [DecidableEq V] [DecidableEq E]

omit [DecidableEq L] in
lemma union_limit (labels : Finset L) (parts : L → Finset V) (c : ℕ)
    (bound : ∀ i, (parts i).card ≤ c) :
    (labels.biUnion parts).card ≤ labels.card * c := by
  apply card_biUnion_le.trans
  exact sum_le_card_nsmul labels (fun i => (parts i).card) c (fun i _ => bound i)

/-- Choose the side with fewer fully contained groups. The other side can
have fewer vertices. Arcs are represented by their distinct physical edges.
A split group supplies an internal edge different from all the counted arcs.
No assumption bounds the number of times a path changes groups. -/
theorem charge (whole split : Finset L) (side other : Finset V)
    (group : L → Finset V) (incident : L → Finset E)
    (arcs boundary : Finset E) (witness : L → E)
    (cover : side ⊆ (whole ∪ split).biUnion group)
    (size : ∀ i, (group i).card ≤ 132)
    (load : ∀ i, (incident i).card ≤ 16)
    (expand : whole.card ≤ arcs.card)
    (lost : ∀ e ∈ arcs, e ∉ boundary → ∃ i ∈ split, e ∈ incident i)
    (inside : ∀ i ∈ split, witness i ∈ boundary ∧ witness i ∉ arcs)
    (distinct : Set.InjOn witness ↑split) :
    min side.card other.card ≤ 2244 * boundary.card := by
  have volume := (card_le_card cover).trans (union_limit _ group 132 size)
  have groups := card_union_le whole split
  have edges : arcs ⊆ (arcs ∩ boundary) ∪ split.biUnion incident := by
    intro e he
    by_cases h : e ∈ boundary
    · exact mem_union_left _ (mem_inter.mpr ⟨he, h⟩)
    · exact mem_union_right _ (mem_biUnion.mpr (lost e he h))
  have leakage := (card_le_card edges).trans (card_union_le _ _)
  have costs := union_limit split incident 16 load
  have disj : Disjoint (split.image witness) (arcs ∩ boundary) := by
    apply disjoint_left.mpr
    intro e he he'
    obtain ⟨i, hi, rfl⟩ := mem_image.mp he
    exact (inside i hi).2 (mem_inter.mp he').1
  have paid : split.image witness ∪ (arcs ∩ boundary) ⊆ boundary := by
    intro e he
    rcases mem_union.mp he with h | h
    · obtain ⟨i, hi, rfl⟩ := mem_image.mp h
      exact (inside i hi).1
    · exact (mem_inter.mp h).2
  have budget := card_le_card paid
  rw [card_union_of_disjoint disj, card_image_iff.mpr distinct] at budget
  omega

#print axioms charge
end ExpansionCheck
