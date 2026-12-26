import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

namespace OrbitLoss
open Finset

variable {V : Type} [DecidableEq V]

/-- One positive site. Earlier replies may increase. Deleting the sole
    forward position while freezing the first trace bounds the drop. -/
theorem frozen {H : Type} [Preorder H] (P : Finset V → H → Finset V)
    (x y : Finset V) (l r : H) (b : ℕ)
    (mono : ∀ X Y i j, X ⊆ Y → i ≤ j → P X i ⊆ P Y j)
    (earlier : l ≤ r)
    (bounded : ((P x l) \ (P (x ∩ y) l)).card ≤ b) :
    ((P x l) \ (P y r)).card ≤ b := by
  refine le_trans (card_le_card ?_) bounded
  intro z hz
  rcases mem_sdiff.mp hz with ⟨h1,h2⟩
  exact mem_sdiff.mpr ⟨h1, fun h => h2 (mono _ _ _ _ inter_subset_right earlier h)⟩

/-- Any reverse edge omitted by both predictions is still a visible
    reverse edge in the two proposed words. -/
theorem cover (x y u v : Finset V) (d b c : ℕ)
    (yes : x ⊆ u) (no : v ⊆ y)
    (diff : y.card = x.card + d)
    (near : (y \ x).card = d + 1)
    (loss : (u \ v).card ≤ b) (window : v.card ≤ u.card + c) :
    (u \ x).card ≤ d+b ∧ (y \ v).card ≤ d+b ∧
    d+1 ≤ b+c + ((y \ x) ∩ (u \ x)).card + ((y \ x) ∩ (y \ v)).card := by
  have J := card_le_card yes
  have K := card_le_card no
  have U := card_sdiff_add_card_inter u v
  have W := card_sdiff_add_card_inter v u
  rw [inter_comm v u] at W
  have a := card_sdiff yes
  have e := card_sdiff no
  have rest : y \ x ⊆ (v \ u) ∪ ((y \ x) ∩ (u \ x)) ∪ ((y \ x) ∩ (y \ v)) := by
    intro i h
    obtain ⟨hy,hx⟩ := mem_sdiff.mp h
    by_cases hv : i ∈ v
    · apply mem_union_left
      by_cases hu : i ∈ u
      · exact mem_union_right _ (mem_inter.mpr ⟨h, mem_sdiff.mpr ⟨hu,hx⟩⟩)
      · exact mem_union_left _ (mem_sdiff.mpr ⟨hv,hu⟩)
    · exact mem_union_right _ (mem_inter.mpr ⟨h, mem_sdiff.mpr ⟨hy,hv⟩⟩)
  have upper := (card_le_card rest).trans ((card_union_le _ _).trans
    (Nat.add_le_add_right (card_union_le _ _) _))
  omega

/-- The weight rule for keeping every edge on a successful word or
    else deleting the first g present edges has loss at most g+1. -/
theorem cap (w g : ℕ) (a b : Bool) :
    (if a then w+1 else w+1-g) ≤ (if b then w else w-g) + (g+1) := by
  cases a <;> cases b <;> simp <;> omega

#print axioms frozen
#print axioms cover
#print axioms cap
end OrbitLoss
