import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

namespace TreeScore

/-- A single total can fix all possibly different tree states on
comparable inputs. -/
theorem flat {I : Type} [Fintype I] (a b : I → ℕ) (le : ∀ i, a i ≤ b i)
    (eq : ∑ i, a i = ∑ i, b i) : a = b := by
  funext i
  by_contra ne
  have h : ∑ j, a j < ∑ j, b j :=
    Finset.sum_lt_sum (fun j _ => le j)
      ⟨i, Finset.mem_univ _, lt_of_le_of_ne (le i) ne⟩
  exact h.ne eq

/-- The varying edges of a nontrivial copy pattern cannot grow into a
different connected pattern of equal-size local rows. -/
theorem component {V : Type} (edge edge' : V → V → Prop) (root : V)
    (start : ∃ v, edge root v)
    (symm : ∀ a b, edge a b → edge b a)
    (localRows : ∀ a b, edge a b → ∀ c, edge' a c → edge a c)
    (conn : ∀ a b, edge' a b → Relation.ReflTransGen edge' root a) :
    ∀ a b, edge' a b → edge a b := by
  have prop : ∀ a, Relation.ReflTransGen edge' root a → ∃ b, edge a b := by
    intro a path
    induction path with
    | refl => exact start
    | tail _ last ih =>
      obtain ⟨b, hb⟩ := ih
      exact ⟨_, symm _ _ (localRows _ _ hb _ last)⟩
  intro a b h
  obtain ⟨c,hc⟩ := prop a (conn a b h)
  exact localRows a c hc b h

/-- On known-size lists, a positive opposite test works. -/
theorem opposite {V : Type} [DecidableEq V] (S : Finset V) (v : V) :
    S.card ≤ (S.erase v).card ↔ v ∉ S := by
  constructor
  · intro h hv
    exact (Nat.not_le_of_lt (Finset.card_erase_lt_of_mem hv)) h
  · intro h
    simp [Finset.erase_eq_of_not_mem h]

#print axioms flat
#print axioms component
#print axioms opposite
end TreeScore
