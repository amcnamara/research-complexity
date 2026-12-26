import Mathlib.Data.Fintype.Card

namespace EdgeSurplus
open Finset

/-- Restrict to a set S of positions. Eligible children have index
    outside S and already pass their test. -/
theorem accepts {V : Type} [Fintype V] [DecidableEq V]
    (S x pass : Finset V) (separate : Disjoint S x)
    (child : ∀ i, i ∉ S → i ∉ x → i ∈ pass) :
    Fintype.card V ≤ S.card + x.card + pass.card := by
  have cov : (univ : Finset V) ⊆ (S ∪ x) ∪ pass := by
    intro i _
    by_cases h : i ∈ S ∪ x
    · exact mem_union_left _ h
    · exact mem_union_right _ (child i (fun p => h (mem_union_left _ p))
        (fun p => h (mem_union_right _ p)))
  have hh := (card_le_card cov).trans (card_union_le (S ∪ x) pass)
  rwa [card_univ, card_union_of_disjoint separate] at hh

theorem rejects {V : Type} [Fintype V] [DecidableEq V]
    (S y pass : Finset V) (t : ℕ) (room : S.card + t < y.card)
    (eligible : ∀ i ∈ pass, i ∉ S)
    (child : ∀ i, i ∉ S → i ∈ y → i ∉ pass) :
    S.card + t + pass.card < Fintype.card V := by
  have disj : Disjoint y pass := by
    exact disjoint_left.mpr (fun {i} hi hp => child i (eligible i hp) hi hp)
  have hh := card_le_univ (y ∪ pass)
  rw [card_union_of_disjoint disj] at hh
  exact lt_of_lt_of_le (Nat.add_lt_add_right room _) hh

#print axioms accepts
#print axioms rejects
end EdgeSurplus
