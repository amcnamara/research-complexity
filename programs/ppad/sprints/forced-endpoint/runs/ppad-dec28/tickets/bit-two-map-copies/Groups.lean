import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/- Compress the selector of a missed, unpruned point. Fix all other bits.
   Tokens force a particular failure on this slice. The second component
   names one leaf of that failure in the selected disjoint group. -/
namespace GroupCharge

variable {S C W I : Type} [LinearOrder C]
variable (first : S → C) (bad : C → S → Prop)
  (least : ∀ s c, bad c s → first s ≤ c)
  (code : S → W) (forces : ∀ s t, code s = code t → bad (first s) t)
  (leaf : S → I) (recover : ∀ s t, first s = first t → leaf s = leaf t → s = t)

include least forces in
theorem same_clause {s t : S} (h : code s = code t) : first s = first t :=
  le_antisymm (least s _ (forces t s h.symm)) (least t _ (forces s t h))

include least forces recover in
theorem inject : Function.Injective (fun s => (code s, leaf s)) := by
  intro s t h
  exact recover s t (same_clause first bad least code forces (congrArg Prod.fst h))
    (congrArg Prod.snd h)

include least forces recover in
theorem bound [Fintype S] [Fintype W] [Fintype I] :
    Fintype.card S ≤ Fintype.card W * Fintype.card I := by
  rw [← Fintype.card_prod]
  exact Fintype.card_le_of_injective _ (inject first bad least code forces leaf recover)

#print axioms same_clause
#print axioms inject
#print axioms bound
end GroupCharge
