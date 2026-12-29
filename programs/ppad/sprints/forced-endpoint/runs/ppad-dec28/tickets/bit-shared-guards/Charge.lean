import Mathlib.Data.Finset.Card

/- Physical gates are numbered once. A port is traced through unary
   negations to a binary predecessor or to a signed terminal (none). -/
namespace SharedGuards
open Finset

variable {s : ℕ}
abbrev Port (s : ℕ) := Option (Fin s)

def feeds (left right : Fin s → Port s) (u v : Fin s) : Prop :=
  left v = some u ∨ right v = some u

theorem unique {left right : Fin s → Port s} {u u' v : Fin s}
    (h : left v = none ∨ right v = none)
    (a : feeds left right u v) (b : feeds left right u' v) : u = u' := by
  rcases h with h | h
  · simp [feeds, h] at a b
    exact Option.some.inj (a.symm.trans b)
  · simp [feeds, h] at a b
    exact Option.some.inj (a.symm.trans b)

/-- Ignore a possible final gate. A guard has a terminal on at least
    one port, and each remaining unprotected gate has a guard consumer.
    Neither a fan-out bound nor a prescribed assignment is needed. -/
theorem charge (plain guards : Finset (Fin s)) (last : Fin s)
    (left right : Fin s → Port s)
    (terminal : ∀ v ∈ guards, left v = none ∨ right v = none)
    (next : ∀ u ∈ plain, u ≠ last → ∃ v ∈ guards, feeds left right u v) :
    plain.card ≤ guards.card + 1 := by
  classical
  have existsEdge : ∀ u ∈ plain.erase last, ∃ v ∈ guards, feeds left right u v := by
    intro u hu
    exact next u (mem_erase.mp hu).2 (mem_erase.mp hu).1
  choose! f hf using existsEdge
  have bound : (plain.erase last).card ≤ guards.card := by
    apply card_le_card_of_injOn f
    · exact fun i hi => (hf i hi).1
    · intro i hi j hj he
      apply unique (terminal _ (hf i hi).1) (hf i hi).2
      rw [he]
      exact (hf j hj).2
  have sub : plain ⊆ insert last (plain.erase last) := by
    intro u hu
    by_cases he : u = last
    · exact mem_insert.mpr (.inl he)
    · exact mem_insert.mpr (.inr (mem_erase.mpr ⟨he, hu⟩))
  exact (card_le_card sub).trans ((card_insert_le _ _).trans (Nat.add_le_add_right bound 1))

/-- A binary gate with an actual constant either returns that constant
    or passes its other operand unchanged, simultaneously on all rows. -/
def gate (isOr x y : Bool) : Bool := if isOr then x || y else x && y

theorem contract (isOr c : Bool) :
    ∃ pass : Bool, ∀ x : Bool, gate isOr c x = (if pass then x else c) ∧
        gate isOr x c = (if pass then x else c) := by
  refine ⟨decide (isOr ≠ c), ?_⟩
  intro x
  cases isOr <;> cases c <;> cases x <;> decide

#print axioms charge
#print axioms contract
end SharedGuards
