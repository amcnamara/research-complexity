import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Finite extraction of reverse positions and one simultaneous obstruction. -/

namespace Reverse
open Classical

variable {I P X : Type}

/-- X indexes input pairs. 'reply' includes the legal answers at all consistent
steps, including those outside the actual walk. The hardness input excludes a
forward-only solution by this source on each restricted product. -/
theorem hit [Fintype I] (domain : I → X → Prop) (reply reverse : X → P → Prop)
    (pool : Finset P) (ports : I → Finset P)
    (allowed : ∀ i x p, domain i x → reply x p → p ∈ ports i)
    (confined : ∀ i x p, domain i x → reply x p → reverse x p → p ∈ pool)
    (hard : ∀ i, ¬ (∀ x p, domain i x → reply x p → ¬ reverse x p))
    (apart : ∀ i j p, p ∈ ports i → p ∈ ports j → i = j) :
    Fintype.card I ≤ pool.card := by
  have witness : ∀ i, ∃ p : ↥pool, p.val ∈ ports i := by
    intro i
    by_contra hn
    apply hard i
    intro x p hx hr hb
    exact hn ⟨⟨p, confined i x p hx hr hb⟩, allowed i x p hx hr⟩
  let f := fun i => Classical.choose (witness i)
  have inj : Function.Injective f := by
    intro i j hij
    have hi : (f i).val ∈ ports i := Classical.choose_spec (witness i)
    have hj : (f j).val ∈ ports j := Classical.choose_spec (witness j)
    rw [hij] at hi
    exact apart i j _ hi hj
  simpa using Fintype.card_le_of_injective f inj

/-- For a finite uniform draw, a global overflow bound plus the individual
failure bounds suffice. No independence between pools is needed. -/
theorem simultaneous [Fintype I] [DecidableEq X] (draws overflow : Finset X) (miss : I → Finset X)
    (bound : overflow.card + ∑ i, (miss i).card < draws.card) :
    ∃ x ∈ draws, x ∉ overflow ∧ ∀ i, x ∉ miss i := by
  let bad := Finset.univ.biUnion miss
  have hb : bad.card ≤ ∑ i, (miss i).card := Finset.card_biUnion_le
  have ht : (overflow ∪ bad).card < draws.card :=
    lt_of_le_of_lt (Finset.card_union_le _ _) (lt_of_le_of_lt (Nat.add_le_add_left hb _) bound)
  have avoid : ∃ x ∈ draws, x ∉ overflow ∪ bad := by
    by_contra hn
    have sub : draws ⊆ overflow ∪ bad := by
      intro x hx
      by_contra h
      exact hn ⟨x, hx, h⟩
    exact Nat.not_le.mpr ht (Finset.card_le_card sub)
  obtain ⟨x, hx, good⟩ := avoid
  refine ⟨x, hx, fun h => good (Finset.mem_union_left _ h), ?_⟩
  intro i hi
  exact good (Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, hi⟩))

/-- The same padding choices work for every test. -/
theorem fill [DecidableEq P] (marks x y : Finset P) (pool : I → Finset P)
    (k : ℕ) (keep : marks ⊆ y) (safe : Disjoint x marks)
    (many : ∀ i, k ≤ (marks ∩ pool i).card) :
    ∀ i, k ≤ ((y \ x) ∩ pool i).card := by
  intro i
  apply (many i).trans
  apply Finset.card_le_card
  intro p hp
  obtain ⟨hm, hi⟩ := Finset.mem_inter.mp hp
  exact Finset.mem_inter.mpr
    ⟨Finset.mem_sdiff.mpr ⟨keep hm, fun hx => Finset.disjoint_left.mp safe hx hm⟩, hi⟩

#print axioms hit
#print axioms simultaneous
#print axioms fill
end Reverse
