import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RandomMask
open Finset

/-- Number c of compatible guessed pairs in a single bin, after
    multiplying the desired probability inequality by its denominator. -/
theorem binGuess (c : ℕ) : 2*c ≤ 2^c := by
  induction c with
  | zero => decide
  | succ c ih =>
    rw [pow_succ]
    by_cases z : c = 0
    · subst c; decide
    omega

variable {α : Type} [DecidableEq α]

/-- A demand fails the threshold exactly when h of its labels vanish. -/
theorem failDemand (D E : Finset α) (h j : ℕ) (size : D.card + 1 = h+j) :
    (D \ E).card < j ↔ ∃ Y ⊆ D ∩ E, Y.card = h := by
  have n := card_sdiff_add_card_inter D E
  constructor
  · intro few
    exact exists_subset_card_eq (by omega)
  · rintro ⟨Y, sub, eq⟩
    have cap := card_le_card sub
    omega

/-- If an erasure hits an entire demand then any accepting response
    must have pre-guessed at least j of its selected low links. -/
theorem rescue (D E J : Finset α) (j : ℕ) (hit : D ⊆ E)
    (pass : j ≤ (D \ (E \ J)).card) : j ≤ J.card := by
  apply pass.trans
  apply card_le_card
  intro i hi
  obtain ⟨a,b⟩ := mem_sdiff.mp hi
  by_contra miss
  exact b (mem_sdiff.mpr ⟨hit a, miss⟩)

/-- Disjoint bad masks force large total fractional certificate weight. -/
theorem disjointPrice {β : Type} (D : Finset β) (parts : β → Finset α)
    (apart : Set.PairwiseDisjoint (D : Set β) parts)
    (w : α → ℝ) (hit : ∀ i ∈ D, 1 ≤ ∑ a ∈ parts i, w a) :
    (D.card : ℝ) ≤ ∑ a ∈ D.biUnion parts, w a := by
  rw [sum_biUnion apart]
  simpa using sum_le_sum hit

#print axioms binGuess
#print axioms failDemand
#print axioms rescue
#print axioms disjointPrice
end RandomMask
