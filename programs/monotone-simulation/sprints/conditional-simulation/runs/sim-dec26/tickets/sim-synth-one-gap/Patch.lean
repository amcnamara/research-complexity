import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace SingleGap
open Finset

/-- A vertex set omitting at least one endpoint of every reserved pair
    injects into the old clique minus the repurposed vertices. -/
theorem remainder {α : Type} [DecidableEq α]
    (old extras chosen : Finset α) (mate : α → α)
    (left : chosen ⊆ old ∪ extras)
    (lands : ∀ x ∈ extras, mate x ∈ old)
    (different : Set.InjOn mate (extras : Set α))
    (omits : ∀ x ∈ extras, x ∈ chosen → mate x ∉ chosen) :
    chosen.card ≤ old.card := by
  let f := fun x => if x ∈ old then x else mate x
  have extra : ∀ x ∈ chosen, x ∉ old → x ∈ extras :=
    fun x hx h => (mem_union.mp (left hx)).resolve_left h
  have inj : Set.InjOn f (chosen : Set α) := by
    intro x hx y hy eq
    simp only [f] at eq
    split_ifs at eq with a b c
    · exact eq
    · exact False.elim (omits y (extra y hy b) hy (eq ▸ hx))
    · exact False.elim (omits x (extra x hx a) hx (eq.symm ▸ hy))
    · exact different (extra x hx a) (extra y hy c) eq
  have sub : chosen.image f ⊆ old := by
    intro z hz
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hz
    by_cases h : x ∈ old
    · simpa only [f, if_pos h] using h
    · simpa only [f, if_neg h] using lands x (extra x hx h)
  rw [← card_image_of_injOn inj]
  exact card_le_card sub

/-- After deleting old contacts with the hard block, the balancing cost
    is at most seven units if a unit is the product of the two widths. -/
theorem changes (m m' s after lost unit : ℕ)
    (old : after+lost+s = m) (room : s ≤ m')
    (touched : lost ≤ 2*unit)
    (dec : m ≤ m'+5*unit) (inc : m' ≤ m+5*unit) :
    (m'-s-after)+(after-(m'-s)) ≤ 7*unit ∧
    5*unit+lost+(m'-s-after)+(after-(m'-s)) ≤ 14*unit := by omega

/-- The new panel contains isolated choices besides the variable graph.
    A false variable graph cannot supply enough distinct vertices. -/
theorem falseCap (k d b real dummy t : ℕ)
    (target : d = b+1) (room : d ≤ k)
    (fromReal : real < b) (independent : dummy ≤ 1)
    (fromRest : t ≤ k-d) : real+dummy+t < k := by omega

#print axioms remainder
#print axioms changes
#print axioms falseCap
end SingleGap
