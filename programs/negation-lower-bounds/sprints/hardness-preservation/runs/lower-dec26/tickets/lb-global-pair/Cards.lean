import Mathlib.Data.Finset.Card

namespace OrbitCards
open Finset

variable {V : Type} [DecidableEq V]

/-- Forced exclusions must all be paid from the flagged positions. -/
theorem removed (y flags allowed z : Finset V) (t d : ℕ)
    (hy : y.card = t + d) (hz : z.card = t)
    (sub : z ⊆ y) (flagged : y \ z ⊆ flags)
    (control : ∀ i ∈ y, i ∈ flags → i ∈ allowed) :
    y \ z ⊆ allowed ∧ (y \ z).card = d := by
  constructor
  · intro i hi
    exact control i (mem_sdiff.mp hi).1 (flagged hi)
  · rw [card_sdiff sub, hy, hz]
    omega

/-- On an upper word one successful colouring makes all feasible
    words with the same label identical. -/
theorem unique {I : Type} (h : Finset V → I) (allowed y z w : Finset V)
    (d : ℕ) (sy : z ⊆ y) (ty : w ⊆ y)
    (cz : y \ z ⊆ allowed ∧ (y \ z).card = d)
    (cw : y \ w ⊆ allowed ∧ (y \ w).card = d)
    (inj : ∀ a b : Finset V, a ⊆ allowed → b ⊆ allowed →
        a.card = d → b.card = d → h a = h b → a = b)
    (cancel : h z = h w → h (y \ z) = h (y \ w))
    (eq : h z = h w) : z = w := by
  have hs := inj _ _ cz.1 cw.1 cz.2 cw.2 (cancel eq)
  ext i
  by_cases hi : i ∈ y
  · have hh : i ∈ y \ z ↔ i ∈ y \ w := by rw [hs]
    apply not_iff_not.mp
    simpa only [mem_sdiff, hi, true_and] using hh
  · exact iff_of_false (fun h => hi (sy h)) (fun h => hi (ty h))

#print axioms removed
#print axioms unique
end OrbitCards
