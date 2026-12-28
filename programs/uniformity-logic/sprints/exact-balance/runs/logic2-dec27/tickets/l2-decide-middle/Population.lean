import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Calibrated
open Finset
open scoped Classical

-- The three levels may have different undefined labels. One exceptional
-- set of seeds suffices for every requested level, label, and map.
noncomputable def failed (Ω : Finset ℕ) (lo hi : ℕ → Finset ℕ)
    (X : ℕ → ℕ → Finset ℕ) (r : ℕ × ℕ) :=
  Ω.filter fun w => (r.2 ∈ lo r.1 ∧ r.2 ∉ X w r.1) ∨
    (r.2 ∈ X w r.1 ∧ r.2 ∉ hi r.1)

theorem shared (Ω I J : Finset ℕ) (lo hi : ℕ → Finset ℕ)
    (X : ℕ → ℕ → Finset ℕ) (levels : J.card = 3) (labels : 0 < I.card)
    (lower : ∀ k ∈ J, lo k ⊆ I) (actual : ∀ w ∈ Ω, ∀ k ∈ J, X w k ⊆ I)
    (budget : ∀ r ∈ J ×ˢ I, 36*I.card*(failed Ω lo hi X r).card ≤ Ω.card) :
    ∃ bad ⊆ Ω, 12*bad.card ≤ Ω.card ∧
      ∀ w ∈ Ω, w ∉ bad → ∀ k ∈ J, lo k ⊆ X w k ∧ X w k ⊆ hi k := by
  let bad := (J ×ˢ I).biUnion (failed Ω lo hi X)
  have cost : 36*I.card*bad.card ≤ 3*I.card*Ω.card := by
    calc
      _ ≤ 36*I.card*(∑ r ∈ J ×ˢ I, (failed Ω lo hi X r).card) :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ r ∈ J ×ˢ I, 36*I.card*(failed Ω lo hi X r).card := mul_sum _ _ _
      _ ≤ ∑ _r ∈ J ×ˢ I, Ω.card := sum_le_sum budget
      _ = _ := by rw [sum_const_nat (fun _ _ => rfl),card_product,levels]
  have cap : 12*bad.card ≤ Ω.card := by
    apply Nat.le_of_mul_le_mul_left _ labels
    linarith
  refine ⟨bad,biUnion_subset.mpr (fun _ _ => filter_subset _ _),cap,?_⟩
  intro w hw good k hk
  constructor
  · intro i hi1
    by_contra miss
    exact good (mem_biUnion.mpr ⟨(k,i),mem_product.mpr ⟨hk,lower k hk hi1⟩,
      mem_filter.mpr ⟨hw,Or.inl ⟨hi1,miss⟩⟩⟩)
  · intro i hi2
    by_contra miss
    exact good (mem_biUnion.mpr ⟨(k,i),mem_product.mpr ⟨hk,actual w hw k hk hi2⟩,
      mem_filter.mpr ⟨hw,Or.inr ⟨hi2,miss⟩⟩⟩)

-- R may existentially select from a different set of alternatives for
-- each map. Its lower and upper ideal inputs may be distinct.
theorem rectangle (Ω G bad L U : Finset ℕ) (X : ℕ → Finset ℕ)
    (R : ℕ → Finset ℕ → Prop)
    (mono : ∀ g ∈ G, ∀ A B, A ⊆ B → R g A → R g B)
    (good : ∀ w ∈ Ω, w ∉ bad → L ⊆ X w ∧ X w ⊆ U)
    (few : 12*bad.card ≤ Ω.card) :
    let F := ((G ×ˢ Ω).filter fun x => R x.1 (X x.2)).card
    ((∀ g ∈ G, R g L) → 2*(G.card*Ω.card) ≤ 3*F) ∧
    (4*(G.filter fun g => R g U).card ≤ G.card → 3*F ≤ G.card*Ω.card) := by
  let hit := (G ×ˢ Ω).filter fun x => R x.1 (X x.2)
  intro F
  constructor
  · intro all
    have sub : G ×ˢ (Ω \ bad) ⊆ hit := by
      intro x hx
      obtain ⟨hg,h⟩ := mem_product.mp hx
      obtain ⟨hw,ok⟩ := mem_sdiff.mp h
      exact mem_filter.mpr ⟨mem_product.mpr ⟨hg,hw⟩,
        mono _ hg _ _ (good _ hw ok).1 (all _ hg)⟩
    have pay := card_le_card sub
    rw [card_product] at pay
    have plenty : 2*Ω.card ≤ 3*(Ω \ bad).card := by
      have := le_card_sdiff bad Ω
      omega
    change 2*(G.card*Ω.card) ≤ 3*hit.card
    linarith [Nat.mul_le_mul_left G.card plenty]
  · intro scarce
    let yes := G.filter fun g => R g U
    have sub : hit ⊆ (yes ×ˢ Ω) ∪ (G ×ˢ bad) := by
      intro x hx
      obtain ⟨inrect,ok⟩ := mem_filter.mp hx
      obtain ⟨hg,hw⟩ := mem_product.mp inrect
      by_cases hb : x.2 ∈ bad
      · exact mem_union_right _ (mem_product.mpr ⟨hg,hb⟩)
      · have y : x.1 ∈ yes := mem_filter.mpr ⟨hg,mono _ hg _ _ (good _ hw hb).2 ok⟩
        exact mem_union_left _ (mem_product.mpr ⟨y,hw⟩)
    have pay := (card_le_card sub).trans (card_union_le _ _)
    rw [card_product,card_product] at pay
    change 4*yes.card ≤ G.card at scarce
    change 3*hit.card ≤ G.card*Ω.card
    linarith [Nat.mul_le_mul_right Ω.card scarce, Nat.mul_le_mul_left G.card few]

def meets (P U : Finset ℕ) : Prop := ∃ i ∈ P, i ∈ U
def paired (P U : Finset ℕ) (f : ℕ → ℕ) : Prop :=
  ∃ i ∈ P, i ∈ U ∧ ∃ j ∈ U, i ≠ j ∧ f i = f j

theorem single (P A B : Finset ℕ) (sub : A ⊆ B) (h : meets P A) : meets P B := by
  obtain ⟨i,hi,mem⟩ := h
  exact ⟨i,hi,sub mem⟩

-- Use P equal to an entire map bucket for the collision flag.
theorem pair (P A B : Finset ℕ) (f : ℕ → ℕ) (sub : A ⊆ B)
    (h : paired P A f) : paired P B f := by
  obtain ⟨i,hi,mem,j,hj,ne,eq⟩ := h
  exact ⟨i,hi,sub mem,j,sub hj,ne,eq⟩

#print axioms shared
#print axioms rectangle
#print axioms single
#print axioms pair
end Calibrated
