import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Count possible products of the surviving affine factors.
   The names in u can label identical forms. -/
namespace LayerCheck
open Finset

variable {ι : Type*} [DecidableEq ι]

def band (u : Finset ι) (a s : ℕ) :=
  u.powerset.filter fun w => a ≤ w.card ∧ w.card ≤ a + s

/-- Hide s names so that exactly a elements of w remain visible. -/
theorem cover {u w : Finset ι} {a s : ℕ} (ha : a + s ≤ u.card)
    (hw : w ∈ band u a s) :
    ∃ t ∈ u.powersetCard s,
      w ∈ (t.powerset ×ˢ (u \ t).powersetCard a).image
        (fun p : Finset ι × Finset ι => p.1 ∪ p.2) := by
  obtain ⟨hsub, hlo, hhi⟩ := mem_filter.mp hw
  have hwu := mem_powerset.mp hsub
  obtain ⟨v, hvw, hv⟩ := exists_subset_card_eq hlo
  have hvu : v ⊆ u := hvw.trans hwu
  have hrem : w \ v ⊆ u \ v := sdiff_subset_sdiff hwu (Subset.refl _)
  obtain ⟨t, ht, htu, hc⟩ := exists_subsuperset_card_eq hrem
    (show (w \ v).card ≤ s by rw [card_sdiff hvw, hv]; omega)
    (by rw [card_sdiff hvu, hv]; omega)
  have hvt : v ⊆ u \ t := by
    intro i hi
    exact mem_sdiff.mpr ⟨hvu hi, fun hit => (mem_sdiff.mp (htu hit)).2 hi⟩
  exact ⟨t, mem_powersetCard.mpr ⟨htu.trans sdiff_subset, hc⟩,
    mem_image.mpr ⟨(w \ v, v), mem_product.mpr
      ⟨mem_powerset.mpr ht, mem_powersetCard.mpr ⟨hvt, hv⟩⟩, sdiff_union_of_subset hvw⟩⟩

theorem band_card (u : Finset ι) (a s : ℕ) (ha : a + s ≤ u.card) :
    (band u a s).card ≤ u.card.choose s * (2^s * (u.card - s).choose a) := by
  let boxes := fun t : Finset ι => (t.powerset ×ˢ (u \ t).powersetCard a).image
    (fun p : Finset ι × Finset ι => p.1 ∪ p.2)
  calc
    _ ≤ ((u.powersetCard s).biUnion boxes).card := card_le_card fun _ hw =>
      mem_biUnion.mpr (cover ha hw)
    _ ≤ ∑ t ∈ u.powersetCard s, (boxes t).card := card_biUnion_le
    _ ≤ ∑ _t ∈ u.powersetCard s, 2^s * (u.card - s).choose a := by
      apply sum_le_sum
      intro t ht
      obtain ⟨htu, hc⟩ := mem_powersetCard.mp ht
      exact card_image_le.trans (by
        rw [card_product, card_powerset, card_powersetCard, card_sdiff htu, hc])
    _ = _ := by rw [sum_const, card_powersetCard]; rfl

/-- After k differences, only d-k through r-k surviving factors can contribute. -/
theorem layer_count (u : Finset ι) (d k : ℕ) (hk : k ≤ d) (hd : d ≤ u.card) :
    (band u (d-k) (u.card-d)).card ≤
      u.card.choose (u.card-d) * (2^(u.card-d) * d.choose k) := by
  have h := band_card u (d-k) (u.card-d) (by omega)
  rw [Nat.sub_sub_self hd, Nat.choose_symm hk] at h
  exact h

#print axioms LayerCheck.layer_count
end LayerCheck
