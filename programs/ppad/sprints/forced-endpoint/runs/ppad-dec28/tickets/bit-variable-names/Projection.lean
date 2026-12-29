import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Tactic.Linarith

namespace VariableNames
open Finset

variable {Slot Bit Word Value : Type} [DecidableEq Bit]

/-- Slots with too much history are fixed outright. In the others a test
    can be realized while retaining all observations from the current path. -/
theorem imitate (enc : Slot → Word → Bit → Value) (r w : ℕ)
    (onto : ∀ (s : Slot) (F : Finset Bit), F.card ≤ r →
      ∀ v : Bit → Value, ∃ u, ∀ i ∈ F, enc s u i = v i)
    (origin : Slot → Word) (raw : Slot → Bit → Value)
    (seen test : Slot → Finset Bit) (locked : Slot → Prop)
    (budget : ∀ s, ¬locked s → (seen s).card + w ≤ r)
    (width : ∀ s, (test s).card ≤ w)
    (same : ∀ s i, locked s ∨ i ∈ seen s → enc s (origin s) i = raw s i) :
    ∃ u : Slot → Word,
      (∀ s, locked s → u s = origin s) ∧
      (∀ s i, i ∈ seen s → enc s (u s) i = enc s (origin s) i) ∧
      ∀ s i, i ∈ test s → enc s (u s) i = raw s i := by
  have one (s : Slot) : ∃ z, (locked s → z = origin s) ∧
      ∀ i ∈ seen s ∪ test s, enc s z i = raw s i := by
    by_cases h : locked s
    · exact ⟨origin s, fun _ => rfl, fun i _ => same s i (.inl h)⟩
    · have sz : (seen s ∪ test s).card ≤ r :=
        (card_union_le _ _).trans ((Nat.add_le_add_left (width s) _).trans (budget s h))
      obtain ⟨z, hz⟩ := onto s _ sz (raw s)
      exact ⟨z, fun hl => (h hl).elim, hz⟩
  choose u hu using one
  exact ⟨u, fun s => (hu s).1,
    fun s i h => ((hu s).2 i (mem_union_left _ h)).trans (same s i (.inr h)).symm,
    fun s i h => (hu s).2 i (mem_union_right _ h)⟩

/-- h extra bits per locked slot, charged to the queries that locked it. -/
theorem exposure (h capacity locks B C : ℕ)
    (large : h ≤ C * capacity) (disjoint : locks * capacity ≤ B) :
    B + locks*h ≤ (C+1) * B := by
  linarith only [Nat.mul_le_mul_left locks large, Nat.mul_le_mul_left C disjoint]

variable {Row Position Label : Type}

/-- If disjoint slot alphabets are used, a common unordered set means
    agreement in every ordered position. -/
theorem ordered (a : Row → Position → Label)
    (sep : ∀ i j s t, a i s = a j t → s = t)
    (sameSet : ∀ i j s, ∃ t, a i s = a j t) (i j : Row) (s : Position) :
    a i s = a j s := by
  obtain ⟨t, ht⟩ := sameSet i j s
  rw [← sep i j s t ht] at ht
  exact ht

end VariableNames
#print axioms VariableNames.imitate
#print axioms VariableNames.exposure
#print axioms VariableNames.ordered
