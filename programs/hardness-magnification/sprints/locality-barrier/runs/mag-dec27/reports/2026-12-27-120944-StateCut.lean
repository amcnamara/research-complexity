import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic

namespace StateCut

variable {X : Type} [Fintype X] [DecidableEq X]

/-- All four exterior and interior words are evaluated on one consistent setting.
    f and g are the two fixed transitions at the selected cuts. -/
theorem between (pre f mid g post : X → X)
    (same : (Finset.univ.image f).card = (Finset.univ.image g).card)
    (floorRank : (Finset.univ.image f).card ≤
      (Finset.univ.image (post ∘ g ∘ mid ∘ f ∘ pre)).card) :
    Set.InjOn (g ∘ mid) ↑(Finset.univ.image f) ∧
    (Finset.univ.image f).image (g ∘ mid) = Finset.univ.image g := by
  let A := Finset.univ.image f
  let B := Finset.univ.image g
  let T := A.image (g ∘ mid)
  have sub : T ⊆ B := by
    intro z hz
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hz
    exact Finset.mem_image.mpr ⟨mid y, Finset.mem_univ _, rfl⟩
  have cover : Finset.univ.image (post ∘ g ∘ mid ∘ f ∘ pre) ⊆ T.image post := by
    intro z hz
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp hz
    refine Finset.mem_image.mpr ⟨g (mid (f (pre x))), ?_, rfl⟩
    refine Finset.mem_image.mpr ⟨f (pre x), ?_, rfl⟩
    exact Finset.mem_image.mpr ⟨pre x, Finset.mem_univ _, rfl⟩
  have lower : A.card ≤ T.card :=
    floorRank.trans ((Finset.card_le_card cover).trans Finset.card_image_le)
  exact ⟨Finset.card_image_iff.mp (le_antisymm Finset.card_image_le lower),
    Finset.eq_of_subset_of_card_le sub (same.symm.le.trans lower)⟩

#print axioms between
end StateCut
