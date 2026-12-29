import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image

/-! Count physical boundary slots in a selected cone.
The gate-level selection and concentration hypotheses are external. -/
namespace ExtensionCharge
open Finset
open scoped Classical

/-- At least one internal slot per included gate other than the top.
The map selects a consuming slot. Slots are counted even on repeated use. -/
theorem boundary {I S : Type*} (gates : Finset I) (inside outside : Finset S)
    (slot : I → S) (consumed : ∀ i ∈ gates, slot i ∈ inside)
    (distinct : Set.InjOn slot gates)
    (total : inside.card + outside.card ≤ 2 * (gates.card + 1)) :
    outside.card ≤ gates.card + 2 := by
  have sub : gates.image slot ⊆ inside := by
    intro s hs
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hs
    exact consumed i hi
  have count := card_le_card sub
  rw [card_image_iff.mpr distinct] at count
  omega

/-- N is the number of probes and d the allowed stopped count.
When the top changes at least N - d times, obtain the integer form of (20). -/
theorem count {F S : Type*} (N d r : ℕ) (top : Finset F) (outside : Finset S)
    (changes : S → Finset F) (high : N ≤ top.card + d)
    (stop : ∀ s ∈ outside, (changes s).card ≤ d)
    (slots : outside.card ≤ r + 2)
    (witness : ∀ f ∈ top, ∃ s ∈ outside, f ∈ changes s) :
    N ≤ (r + 3) * d := by
  have sub : top ⊆ outside.biUnion changes := by
    intro f hf
    exact mem_biUnion.mpr (witness f hf)
  have h : top.card ≤ (r + 2) * d := by
    calc
      _ ≤ (outside.biUnion changes).card := card_le_card sub
      _ ≤ ∑ s ∈ outside, (changes s).card := card_biUnion_le
      _ ≤ ∑ _ ∈ outside, d := sum_le_sum stop
      _ = outside.card * d := by simp
      _ ≤ _ := Nat.mul_le_mul_right d slots
  rw [show (r + 3) * d = (r + 2) * d + d from Nat.succ_mul (r+2) d]
  omega

#print axioms boundary
#print axioms count
end ExtensionCharge
