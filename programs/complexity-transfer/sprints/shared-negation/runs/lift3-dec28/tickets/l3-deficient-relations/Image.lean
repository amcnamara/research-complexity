import Mathlib.Data.Finset.Card

namespace ImageCount

variable {X Y I : Type} [DecidableEq Y]

/-- Thresholding each destination image separately and OR-ing the results
    gives the exact threshold if at least one map is injective on the set. -/
theorem some_map (S : Finset X) (f : I → X → Y) (q : ℕ)
    (good : ∃ i, Set.InjOn (f i) (S : Set X)) :
    (∃ i, q ≤ (S.image (f i)).card) ↔ q ≤ S.card := by
  constructor
  · rintro ⟨i, hl⟩
    exact hl.trans Finset.card_image_le
  · intro hl
    obtain ⟨i, hi⟩ := good
    exact ⟨i, (Finset.card_image_iff.mpr hi).symm ▸ hl⟩

/-- Clipping above the width budget by charging the entire kernel is safe. -/
theorem guard (raw projected hidden rank retained charged cap s : Nat)
    (budget : raw ≤ cap)
    (inside : projected ≤ raw)
    (loss : rank + hidden ≤ projected)
    (estimate : charged ≤ retained)
    (pass : cap ≤ raw - projected + hidden + charged + s) :
    rank ≤ retained + s := by omega

#print axioms some_map
#print axioms guard
end ImageCount
