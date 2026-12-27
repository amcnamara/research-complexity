import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Exact acceptance from one identifier. The seed estimates below use
integer counts, with no product or independence assumption across pairs. -/

namespace SparseDecision
open Finset

variable {X D I V Z S T : Type*}

/-- Block agreement must determine the whole input. Only positives need
distinct identifiers. In particular a negative can share a positive label. -/
theorem accept_iff (Y : Set X) (f : X → V) (block : I → X → D)
    [Nonempty I] (cover : ∀ x y, (∀ i, block i x = block i y) → x = y)
    (inj : Set.InjOn f Y) (x : X) :
    (∀ i, ∃ y ∈ Y, f y = f x ∧ block i y = block i x) ↔ x ∈ Y := by
  constructor
  · intro pass
    obtain ⟨i⟩ := ‹Nonempty I›
    obtain ⟨y, hy, fy, _⟩ := pass i
    have eq : y = x := by
      apply cover
      intro j
      obtain ⟨z, hz, fz, bj⟩ := pass j
      rw [inj hy hz (fy.trans fz.symm)]
      exact bj
    exact eq ▸ hy
  · exact fun hx _ => ⟨x, hx, rfl, rfl⟩

/-- Bad seeds for a single pair. -/
noncomputable def misses (U : Finset S) (z : S → X → Z) (x y : X) : Finset S := by
  classical
  exact U.filter fun u => x ≠ y ∧ z u x = z u y

/-- One seed works for the whole set, assuming only pairwise failure caps. -/
theorem choose_seed (Y : Finset X) (U : Finset S) (z : S → X → Z) (r : ℕ)
    (cost : Y.card * Y.card * r < U.card)
    (fail : ∀ x ∈ Y, ∀ y ∈ Y, (misses U z x y).card ≤ r) :
    ∃ u ∈ U, Set.InjOn (z u) ↑Y := by
  classical
  let bad := (Y ×ˢ Y).biUnion fun xy => misses U z xy.1 xy.2
  have small : bad.card < U.card := calc
    bad.card ≤ ∑ xy ∈ Y ×ˢ Y, (misses U z xy.1 xy.2).card := card_biUnion_le
    _ ≤ ∑ _xy ∈ Y ×ˢ Y, r := by
      refine sum_le_sum ?_
      intro xy h
      exact fail _ (mem_product.mp h).1 _ (mem_product.mp h).2
    _ = Y.card * Y.card * r := by rw [sum_const, card_product]; rfl
    _ < U.card := cost
  obtain ⟨u, hu, live⟩ := not_subset.mp (mt card_le_card (not_le.mpr small))
  refine ⟨u, hu, ?_⟩
  intro x hx y hy e
  refine Classical.byContradiction fun ne => ?_
  apply live
  exact mem_biUnion.mpr ⟨(x, y), mem_product.mpr ⟨hx, hy⟩,
    mem_filter.mpr ⟨hu, ne, e⟩⟩

/-- First choose the intermediate map, then compress. The second price
applies to each pair of distinct intermediate vectors, never to all
vectors simultaneously. -/
theorem decide (Y : Finset X) (U : Finset S) (W : Finset T)
    (z : S → X → Z) (h : T → Z → V) (r q : ℕ)
    (first : Y.card * Y.card * r < U.card)
    (firstCap : ∀ x ∈ Y, ∀ y ∈ Y, (misses U z x y).card ≤ r)
    (second : Y.card * Y.card * q < W.card)
    (secondCap : ∀ a b, (misses W h a b).card ≤ q)
    (block : I → X → D) [Nonempty I]
    (cover : ∀ x y, (∀ i, block i x = block i y) → x = y) :
    ∃ u ∈ U, ∃ v ∈ W, ∀ x,
      (∀ i, ∃ y ∈ Y, h v (z u y) = h v (z u x) ∧ block i y = block i x) ↔ x ∈ Y := by
  classical
  obtain ⟨u, hu, inj⟩ := choose_seed Y U z r first firstCap
  have cap : ∀ x ∈ Y, ∀ y ∈ Y, (misses W (fun v => h v ∘ z u) x y).card ≤ q := by
    intro x hx y hy
    refine le_trans (card_le_card ?_) (secondCap (z u x) (z u y))
    intro v hv
    obtain ⟨hw, ne, e⟩ := mem_filter.mp hv
    exact mem_filter.mpr ⟨hw, fun a => ne (inj hx hy a), e⟩
  obtain ⟨v, hv, hj⟩ := choose_seed Y W (fun v => h v ∘ z u) q second cap
  exact ⟨u, hu, v, hv, accept_iff ↑Y (h v ∘ z u) block cover hj⟩

#print axioms accept_iff
#print axioms choose_seed
#print axioms decide

end SparseDecision
