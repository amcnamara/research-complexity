import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Basic

open Finset

namespace FiberRank

/-- A heavy word in a contributing monomial must contain all shift
positions if the shift positions avoid the toggle words. -/
theorem singleWord {X J : Type*} [DecidableEq X]
    (shift toggle : Finset X) (word : X → J) (j : J)
    (small : toggle.card < shift.card)
    (apart : ∀ x ∈ shift, ∀ y ∈ toggle, word x ≠ word y)
    [DecidableEq J]
    (heavy : shift.card ≤ ((shift ∪ toggle).filter (fun x => word x = j)).card) :
    ∀ x ∈ shift, word x = j := by
  by_cases hj : ∃ y ∈ toggle, word y = j
  · obtain ⟨y, hy, e⟩ := hj
    have bound : (shift ∪ toggle).filter (fun x => word x = j) ⊆ toggle := by
      intro x hx
      obtain ⟨mem, hxj⟩ := mem_filter.mp hx
      exact (mem_union.mp mem).resolve_left (fun h => apart x h y hy (hxj.trans e.symm))
    exact (Nat.not_le_of_gt small (heavy.trans (card_le_card bound))).elim
  · have bound : (shift ∪ toggle).filter (fun x => word x = j) ⊆ shift := by
      intro x hx
      obtain ⟨mem, hxj⟩ := mem_filter.mp hx
      exact (mem_union.mp mem).resolve_right (fun h => hj ⟨x, h, hxj⟩)
    have h := eq_of_subset_of_card_le bound heavy
    intro x hx
    exact (mem_filter.mp (h.symm ▸ hx : x ∈ (shift ∪ toggle).filter (fun z => word z = j))).2

/-- A set of good bases and a witnessing shift for each give the
numerator of the lower bound (30) before division by the cube size. -/
theorem count {X Z : Type*} (good hit : Finset X) (params : Finset Z)
    (shift : X → Z → X) (pick : X → Z)
    (ok : ∀ x ∈ good, pick x ∈ params ∧ shift x (pick x) ∈ hit)
    (inv : ∀ z ∈ params, ∀ x, shift (shift x z) z = x) :
    good.card ≤ hit.card * params.card := by
  rw [← card_product]
  apply card_le_card_of_injOn (fun x => (shift x (pick x), pick x))
  · intro x hx
    exact mem_product.mpr (ok x hx).symm
  · intro x hx y hy h
    obtain ⟨eq, ep⟩ := Prod.mk.inj h
    rw [← inv _ (ok x hx).1 x, ← inv _ (ok y hy).1 y, eq, ep]

/-- Successes force a global relation when the scaled error count
is strictly smaller than the count of good bases for any violation. -/
theorem extend {X : Type*} [DecidableEq X] (distinct accept : Finset X)
    (violation : X → Bool) (bases size : ℕ)
    (low : (distinct \ accept).card * size < bases)
    (mass : (∃ x, violation x = true) →
      bases ≤ (distinct.filter (fun x => violation x = true)).card * size)
    (success : ∀ x ∈ accept, violation x = false) :
    ∀ x, violation x = false := by
  have sub : distinct.filter (fun x => violation x = true) ⊆ distinct \ accept := by
    intro x hx
    obtain ⟨hd, h⟩ := mem_filter.mp hx
    exact mem_sdiff.mpr ⟨hd, fun ha => by simp [success x ha] at h⟩
  intro x
  cases h : violation x with
  | false => rfl
  | true =>
    exact (Nat.not_le_of_gt low ((mass ⟨x, h⟩).trans (Nat.mul_le_mul_right _ (card_le_card sub)))).elim

/-- With affine offsets and a basis, one attained fiber is an
intersection of the basis agreements and one affine system. -/
theorem fiber {I X R : Type*} [AddCommGroup R]
    (basis : Finset I) (row : I → Finset I)
    (inputs : ∀ i, row i ⊆ basis) (out offset : I → X → R)
    (decomp : ∀ i x, out i x = offset i x + ∑ j ∈ row i, out j x)
    (x y : X) :
    (∀ i, out i x = out i y) ↔
      (∀ i ∈ basis, out i x = out i y) ∧ (∀ i, offset i x = offset i y) := by
  constructor
  · intro h
    refine ⟨fun i _ => h i, ?_⟩
    intro i
    have e := h i
    rw [decomp i x, decomp i y, sum_congr rfl (fun j _ => h j)] at e
    exact add_right_cancel e
  · rintro ⟨h, e⟩ i
    rw [decomp i x, decomp i y, e i, sum_congr rfl (fun j hj => h j (inputs i hj))]

#print axioms singleWord
#print axioms count
#print axioms extend
#print axioms fiber
end FiberRank
