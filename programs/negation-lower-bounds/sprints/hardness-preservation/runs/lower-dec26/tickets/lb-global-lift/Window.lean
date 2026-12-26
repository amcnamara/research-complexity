import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range

namespace OrbitWindow
open Finset

/-- A successful forecast contributes at least k extra threshold cuts.
    With no valid forecast, only the forced prefix can pass. -/
theorem score (r m k : ℕ) (hm : r ≤ m) (P : ℕ → Prop) [DecidablePred P]
    (baseline : ∀ j, j < r → P j)
    (hit : Prop)
    (bonus : hit → ∀ j, r ≤ j → j < r + k → P j)
    (sound : ¬hit → ∀ j, r ≤ j → j < m+k → ¬P j) :
    let w := ((range (m+k)).filter P).card
    (hit → r + k ≤ w) ∧ (¬hit → w = r) := by
  have left : range r ⊆ (range (m+k)).filter P := by
    intro j hj
    have h := mem_range.mp hj
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), baseline j h⟩
  constructor
  · intro h
    have sub : range (r+k) ⊆ (range (m+k)).filter P := by
      intro j hj
      have b := mem_range.mp hj
      by_cases e : j < r
      · exact left (mem_range.mpr e)
      · exact mem_filter.mpr ⟨mem_range.mpr (by omega), bonus h j (by omega) b⟩
    simpa using card_le_card sub
  · intro h
    have right : (range (m+k)).filter P ⊆ range r := by
      intro j hj
      obtain ⟨a,b⟩ := mem_filter.mp hj
      by_contra bad
      exact sound h j (Nat.le_of_not_gt (fun e => bad (mem_range.mpr e))) (mem_range.mp a) b
    simp [Subset.antisymm right left]

/-- If two partial labellings match all anchor profiles and the
    remaining labels have unique signatures, the labelling is forced. -/
theorem identify {V I R : Type} (F G : V → V) (A B : V → Prop)
    (profile : V → I) (signature : V → R)
    (rows : ∀ x, A x → profile (F x) = profile (G x))
    (outside : ∀ x, ¬A x → ¬B (F x) ∧ ¬B (G x))
    (cols : ∀ x, ¬A x → signature (F x) = signature (G x))
    (inj : Function.Injective profile)
    (sep : ∀ u v, ¬B u → ¬B v → signature u = signature v → u = v) :
    F = G := by
  funext x
  by_cases hx : A x
  · exact inj (rows x hx)
  · exact sep _ _ (outside x hx).1 (outside x hx).2 (cols x hx)

#print axioms score
#print axioms identify
end OrbitWindow
