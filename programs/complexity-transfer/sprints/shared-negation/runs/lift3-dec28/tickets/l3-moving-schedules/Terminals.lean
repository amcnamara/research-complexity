import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Basic

namespace Terminals

/-- A positive one-hot choice except when the source is absent. -/
theorem opposite {I : Type} (flags : I → Prop) (active : Prop)
    (has : active ↔ ∃ i, flags i)
    (unique : ∀ i j, flags i → flags j → i = j) (i : I) :
    ¬ flags i ↔ ¬ active ∨ ∃ j, j ≠ i ∧ flags j := by
  constructor
  · intro h
    by_cases a : active
    · obtain ⟨j, hj⟩ := has.mp a
      exact Or.inr ⟨j, fun he => h (he ▸ hj), hj⟩
    · exact Or.inl a
  · intro h hi
    rcases h with h|⟨j,hne,hj⟩
    · exact h (has.mpr ⟨i,hi⟩)
    · exact hne (unique j i hj hi)

/-- Signs of terminal presence choose a number of switches. At that
count, the inactive guard is the positive omitted-count threshold. -/
theorem select {I : Type} [DecidableEq I] (S : Finset I) (gate : ℕ → Prop)
    (n : ℕ) (counts : ∀ j, gate j ↔ j = n) (correct : S.card = n) (i : I) :
    (∃ j, gate j ∧ j ≤ (S.erase i).card) ↔ i ∉ S := by
  constructor
  · rintro ⟨j,g,h⟩ mem
    rw [(counts j).mp g, ← correct] at h
    exact Nat.not_le_of_lt (Finset.card_erase_lt_of_mem mem) h
  · intro h
    exact ⟨n, (counts _).mpr rfl, by rw [Finset.erase_eq_of_not_mem h, correct]⟩

/-- Orient every equality channel by its physical bit. The end value
of a path is its starting value shifted by the product of its labels. -/
def route (b : Bool) : List Bool → Bool
  | [] => b
  | c :: cs => route (b ^^ c) cs

theorem carry (b : Bool) (cs : List Bool) :
    route b cs = (b ^^ route false cs) := by
  induction cs generalizing b with
  | nil => cases b <;> rfl
  | cons c cs ih =>
    rw [route, route, ih (b ^^ c), ih (false ^^ c)]
    cases b <;> cases c <;> cases route false cs <;> rfl

#print axioms opposite
#print axioms select
#print axioms carry
end Terminals
