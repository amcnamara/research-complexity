import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace SimultaneousCDF

-- The inclusion criterion for a fixed whole node is monotone in cut order.
theorem whole (k i j : ℕ) (leaf : Prop) (h : i ≤ j)
    (atI : k < i ∨ (leaf ∧ k = i)) :
    k < j ∨ (leaf ∧ k = j) := by
  rcases h.eq_or_lt with e | lt
  · rwa [← e]
  · exact Or.inl (lt_of_le_of_lt (atI.elim le_of_lt (fun a => a.2.le)) lt)

-- Cardinality codes any nested family of whole-node selections.
theorem nested {α : Type*} [DecidableEq α] (menu : Finset (Finset α))
    (nodes : Finset α) (sub : ∀ s ∈ menu, s ⊆ nodes)
    (chain : ∀ s ∈ menu, ∀ t ∈ menu, s ⊆ t ∨ t ⊆ s) :
    menu.card ≤ nodes.card + 1 := by
  have h : Set.InjOn Finset.card (menu : Set (Finset α)) := by
    intro s hs t ht eq
    rcases chain s hs t ht with st | ts
    · exact eq_of_subset_of_card_le st eq.ge
    · exact (eq_of_subset_of_card_le ts eq.le).symm
  have z : menu.image Finset.card ⊆ range (nodes.card + 1) := by
    intro i hi
    obtain ⟨s, hs, rfl⟩ := mem_image.mp hi
    exact mem_range.mpr (Nat.lt_succ_of_le (card_le_card (sub s hs)))
  have result := card_le_card z
  rwa [card_range, card_image_of_injOn h] at result

-- Three CDF errors combine pathwise on the same record.
theorem signed (a b c v : ℝ) (ha : a^2 ≤ v) (hb : b^2 ≤ v) (hc : c^2 ≤ v) :
    (a+b-c)^2 ≤ 9*v := by
  nlinarith [sq_nonneg (a-b), sq_nonneg (a+c), sq_nonneg (b+c)]

#print axioms whole
#print axioms nested
#print axioms signed
end SimultaneousCDF
