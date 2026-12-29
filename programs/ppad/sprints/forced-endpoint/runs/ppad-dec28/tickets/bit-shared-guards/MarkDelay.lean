import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/- A full frame identifies each genuine union row with its nonempty
   subset of axes. The Boolean timer uses one arbitrary deletion. -/
namespace MarkDelay
open Finset
variable {w r a : ℕ}

def due (w r a : ℕ) (U : Finset (Fin w)) : Prop :=
  U.card + r ≤ w + a

def advance (old : Finset (Fin w) → Prop) (U : Finset (Fin w)) : Prop :=
  U.card = 1 ∨ ∀ j ∈ U, old (U.erase j)

theorem oneStep (hr : r ≤ w)
    (old : Finset (Fin w) → Prop)
    (state : ∀ U, U.Nonempty → (old U ↔ due w r a U))
    {U : Finset (Fin w)} {i : Fin w} (hi : i ∈ U) :
    (advance old U ↔ due w r (a+1) U) ∧
    ((U.card = 1 ∨ old (U.erase i)) ↔ due w r (a+1) U) := by
  have pos := card_pos.mpr (show U.Nonempty from ⟨i,hi⟩)
  by_cases e : U.card = 1
  · have h : due w r (a+1) U := by unfold due; omega
    simp [advance, h, e]
  have step : ∀ j ∈ U, old (U.erase j) ↔ due w r (a+1) U := by
    intro j hj
    have card := card_erase_of_mem hj
    have live : (U.erase j).Nonempty := card_pos.mp (by omega)
    rw [state _ live]
    unfold due
    omega
  constructor
  · simp only [advance, e, false_or]
    exact ⟨fun h => (step i hi).mp (h i hi), fun h j hj => (step j hj).mpr h⟩
  · simp [e, step i hi]

theorem full : due w r a univ ↔ r ≤ a := by simp [due]

#print axioms oneStep
#print axioms full
end MarkDelay
