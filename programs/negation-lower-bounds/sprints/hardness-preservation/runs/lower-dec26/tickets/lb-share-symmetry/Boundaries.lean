import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card

namespace Boundaries

/-- Every first positive endpoint at a designated crossing is a minterm,
including in the coordinates outside the designated group. Dualize for zeros. -/
theorem first {V : Type*} [DecidableEq V] (wins : Finset V → Prop)
    (up : ∀ a b, a ⊆ b → wins a → wins b) (s : Finset V) (e : V)
    (yes : wins s) (no : ¬wins (s.erase e))
    (least : ∀ t, wins t → ¬wins (t.erase e) → s.card ≤ t.card)
    : wins s ∧ ∀ t, t ⊂ s → ¬wins t := by
  refine ⟨yes, ?_⟩
  intro t lt good
  have bad : ¬wins (t.erase e) := by
    intro a
    exact no (up _ _ (Finset.erase_subset_erase e lt.1) a)
  exact (Nat.not_le.mpr (Finset.card_lt_card lt)) (least t good bad)

/-- Encode each choice of disjoint endpoint interchanges inside the family.
The given action sends each test pair to one of the two opposite colors. -/
theorem many {V F : Type*} [Fintype F] {d : ℕ}
    (graph : F → V → V → Prop) (a b c : Fin d → V) (h : F)
    (present : ∀ i, graph h (a i) (b i)) (absent : ∀ i, ¬graph h (a i) (c i))
    (copy : (Fin d → Bool) → F)
    (move : ∀ s i, graph (copy s) (a i) (b i) ↔
      graph h (a i) (if s i then b i else c i)) :
    2^d ≤ Fintype.card F := by
  have test (s : Fin d → Bool) (i : Fin d) :
      graph (copy s) (a i) (b i) ↔ s i = true := by
    rw [move]
    cases hsi : s i <;> simp [present, absent]
  have inj : Function.Injective copy := by
    intro s t eq
    funext i
    have k := (test s i).symm.trans (eq ▸ test t i : graph (copy s) (a i) (b i) ↔ t i = true)
    exact Bool.eq_iff_iff.mpr k
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective copy inj

#print axioms first
#print axioms many
end Boundaries
