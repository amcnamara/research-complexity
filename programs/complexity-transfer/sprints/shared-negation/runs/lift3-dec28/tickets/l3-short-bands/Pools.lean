import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A support can depend on the positive and the whole deletion request. Only
its menu is common. The predicate A uses sets of erased padding positions.
-/
namespace ShortBands

open Finset
variable {ι X : Type} [DecidableEq ι]

/-- All deletion requests containing a particular subrequest. -/
def extensions (Y W : Finset ι) (r : ℕ) : Finset (Finset ι) :=
  ((Y \ W).powersetCard r).image (fun E => E ∪ W)

theorem extend_count {Y W : Finset ι} {u : ℕ} (r : ℕ) (h : W ∈ Y.powersetCard u) :
    (extensions Y W r).card ≤ Nat.choose (Y.card - u) r := by
  obtain ⟨hw, hc⟩ := mem_powersetCard.mp h
  unfold extensions
  apply card_image_le.trans
  rw [card_powersetCard, card_sdiff hw, hc]

/-- Requests sharing at least u erasures with U. -/
def requests (Y U : Finset ι) (d u : ℕ) : Finset (Finset ι) :=
  (U ∩ Y).powersetCard u |>.biUnion (fun W => extensions Y W (d-u))

theorem request_bound (Y U : Finset ι) (d u : ℕ) :
    (requests Y U d u).card ≤ Nat.choose U.card u * Nat.choose (Y.card-u) (d-u) := by
  unfold requests
  refine (card_biUnion_le_card_mul _ _ (Nat.choose (Y.card-u) (d-u)) ?_).trans ?_
  · intro W hw
    exact extend_count _ (powersetCard_mono inter_subset_right hw)
  · rw [card_powersetCard]
    exact Nat.mul_le_mul_right _ (Nat.choose_le_choose _ (card_le_card inter_subset_left))

theorem in_requests {Y U D : Finset ι} {d u : ℕ} (hd : D ∈ Y.powersetCard d)
    (hit : u ≤ (D ∩ U).card) : D ∈ requests Y U d u := by
  obtain ⟨hdy, hc⟩ := mem_powersetCard.mp hd
  obtain ⟨W, hw, hwc⟩ := exists_subset_card_eq hit
  have wd : W ⊆ D := hw.trans inter_subset_left
  have wuy : W ⊆ U ∩ Y := subset_inter (hw.trans inter_subset_right) (wd.trans hdy)
  refine mem_biUnion.mpr ⟨W, mem_powersetCard.mpr ⟨wuy, hwc⟩, ?_⟩
  refine mem_image.mpr ⟨D \ W, mem_powersetCard.mpr ⟨?_, ?_⟩, sdiff_union_of_subset wd⟩
  · exact fun i hi => mem_sdiff.mpr ⟨hdy (mem_sdiff.mp hi).1, (mem_sdiff.mp hi).2⟩
  · rw [card_sdiff wd, hc, hwc]

omit [DecidableEq ι] in
/-- A large pool never accepts a column rejected at its legal padding. -/
theorem large_sound (A : X → Finset ι → Prop) (y : X) (Y : Finset ι) (g : ℕ)
    (anti : ∀ E F, E ⊆ F → A y F → A y E)
    (legal : ∀ E ∈ Y.powersetCard g, ¬ A y E)
    {U : Finset ι} (hu : U ⊆ Y) (big : g ≤ U.card) : ¬ A y U := by
  obtain ⟨E, he, hc⟩ := exists_subset_card_eq big
  exact fun yes => legal E (mem_powersetCard.mpr ⟨he.trans hu, hc⟩) (anti E U he yes)

/-- Either OR over large pools covers all rows or there are many pools.
    In the latter case even one row forces the count. -/
theorem pool_dichotomy (A : X → Finset ι → Prop) (pos : X → Prop)
    (Y : Finset ι) (L : Finset (Finset ι)) (g d u : ℕ)
    (serve : ∀ x, pos x → ∀ D ∈ Y.powersetCard d,
      ∃ U ∈ L, A x U ∧ u ≤ (D ∩ U).card) :
    (∀ x, pos x → ∃ U ∈ L, g ≤ U.card ∧ A x U) ∨
    Nat.choose Y.card d ≤ L.card * (Nat.choose (g-1) u * Nat.choose (Y.card-u) (d-u)) := by
  classical
  by_cases h : ∀ x, pos x → ∃ U ∈ L, g ≤ U.card ∧ A x U
  · exact Or.inl h
  right
  obtain ⟨x, hx⟩ := not_forall.mp h
  have xp := (_root_.not_imp.mp hx).1
  have fail := (_root_.not_imp.mp hx).2
  let S := L.filter (fun U => U.card < g)
  have sub : Y.powersetCard d ⊆ S.biUnion (fun U => requests Y U d u) := by
    intro D hD
    obtain ⟨U, hU, hxU, hit⟩ := serve x xp D hD
    have small : U.card < g := lt_of_not_ge fun hge => fail ⟨U, hU, hge, hxU⟩
    exact mem_biUnion.mpr ⟨U, mem_filter.mpr ⟨hU, small⟩, in_requests hD hit⟩
  rw [← card_powersetCard]
  apply (card_le_card sub).trans
  refine (card_biUnion_le_card_mul _ _ (Nat.choose (g-1) u * Nat.choose (Y.card-u) (d-u)) ?_).trans
    (Nat.mul_le_mul_right _ (card_filter_le _ _))
  intro U hU
  have hlt := (mem_filter.mp hU).2
  exact (request_bound Y U d u).trans
    (Nat.mul_le_mul_right _ (Nat.choose_le_choose _ (Nat.le_sub_one_of_lt hlt)))

#print axioms request_bound
#print axioms in_requests
#print axioms large_sound
#print axioms pool_dichotomy

end ShortBands
