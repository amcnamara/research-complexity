import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/- Full-seed windows. A window touches a consecutive interval of tiles.
   Start ranks count windows, not distinct positions. -/
namespace PrefixWindows
open Finset

variable {ι α β : Type}

def begun (windows : Finset ι) (left : ι → ℤ) (x : ℤ) :=
  windows.filter (fun i => left i ≤ x)

def active (windows : Finset ι) (left right : ι → ℤ) (x : ℤ) :=
  windows.filter (fun i => left i ≤ x ∧ x ≤ right i)

/-- Any window hitting the batch already meets its leftmost tile
    or is counted among the new starts. Ties can skip entire ranks. -/
theorem batch [DecidableEq ι] (W : Finset ι) (l r : ι → ℤ) (x y : ℤ) (d : ℕ)
    (xy : x ≤ y) (pos : 0 < d) (light : (active W l r x).card ≤ d)
    (same : (begun W l x).card / d = (begun W l y).card / d) :
    ∃ U : Finset ι, U.card < 2*d ∧
      ∀ t, x ≤ t → t ≤ y → ∀ i ∈ active W l r t, i ∈ U := by
  have sub : begun W l x ⊆ begun W l y := by
    intro i hi
    obtain ⟨hw, hl⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨hw, hl.trans xy⟩
  have few : (begun W l y \ begun W l x).card < d := by
    rw [card_sdiff sub]
    have a := Nat.div_add_mod (begun W l x).card d
    have b := Nat.div_add_mod (begun W l y).card d
    have b' := Nat.mod_lt (begun W l y).card pos
    rw [same] at a
    omega
  refine ⟨active W l r x ∪ (begun W l y \ begun W l x), ?_, ?_⟩
  · exact lt_of_le_of_lt (card_union_le _ _) (by omega)
  · intro t xt ty i hi
    obtain ⟨hw, hl, hr⟩ := mem_filter.mp hi
    by_cases early : l i ≤ x
    · exact mem_union_left _ (mem_filter.mpr ⟨hw, early, xt.trans hr⟩)
    · exact mem_union_right _ (mem_sdiff.mpr
        ⟨mem_filter.mpr ⟨hw, hl.trans ty⟩, fun old => early (mem_filter.mp old).2⟩)

/-- One window has no repeated seed coordinate. The pair (window, coordinate)
    therefore identifies the position even if the windows use different orders. -/
theorem coverage [DecidableEq β] (P : Finset α) (U : Finset ι)
    (which : α → ι) (key : α → β) (d b : ℕ) (pos : 0 < d)
    (small : U.card ≤ 2*d) (large : 2*d*b ≤ P.card)
    (inside : ∀ p ∈ P, which p ∈ U)
    (once : ∀ p ∈ P, ∀ q ∈ P, which p = which q → key p = key q → p = q) :
    b ≤ (P.image key).card := by
  have inject : P.card ≤ (U ×ˢ P.image key).card := by
    apply card_le_card_of_injOn (fun p => (which p, key p))
    · intro p hp
      exact mem_product.mpr ⟨inside p hp, mem_image_of_mem key hp⟩
    · intro p hp q hq same
      exact once p hp q hq (congrArg Prod.fst same) (congrArg Prod.snd same)
  rw [card_product] at inject
  exact Nat.le_of_mul_le_mul_left
    (large.trans (inject.trans (Nat.mul_le_mul_right _ small))) (by omega)

#print axioms batch
#print axioms coverage
end PrefixWindows
