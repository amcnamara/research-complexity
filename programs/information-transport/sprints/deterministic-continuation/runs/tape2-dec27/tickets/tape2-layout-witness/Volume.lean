import Mathlib.Data.Nat.Choose.Vandermonde

/- Use labels (cut, weight) for the application. Occurrences of different labels
   may overlap. The lemma chooses a feasible word with no rare label. -/
namespace WitnessVolume
open Finset

theorem common {α β : Type} [DecidableEq β]
    (words : Finset β) (labels : Finset α) (fiber : α → Finset β)
    (hw : words.Nonempty) (hl : labels.Nonempty) :
    ∃ x ∈ words, ∀ t ∈ labels, x ∈ fiber t →
      words.card ≤ labels.card * (fiber t).card := by
  let bad := fun t => if labels.card * (fiber t).card < words.card then fiber t else ∅
  have small : ∀ t ∈ labels, labels.card * (bad t).card < words.card := by
    intro t _
    unfold bad
    split
    · assumption
    · simpa using card_pos.mpr hw
  have less : (labels.biUnion bad).card < words.card := by
    apply Nat.lt_of_mul_lt_mul_left (a := labels.card)
    calc
      _ ≤ labels.card * ∑ t ∈ labels, (bad t).card :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ t ∈ labels, labels.card * (bad t).card := mul_sum _ _ _
      _ < ∑ _t ∈ labels, words.card := sum_lt_sum_of_nonempty hl small
      _ = _ := by simp
  have exists_good : ∃ x ∈ words, x ∉ labels.biUnion bad := by
    apply Classical.byContradiction
    intro h
    have sub : words ⊆ labels.biUnion bad := by
      intro x hx
      apply Classical.byContradiction
      intro out
      exact h ⟨x, hx, out⟩
    exact (Nat.not_lt.mpr (card_le_card sub)) less
  obtain ⟨x, hx, good⟩ := exists_good
  refine ⟨x, hx, ?_⟩
  intro t ht mem
  apply Nat.le_of_not_lt
  intro rare
  exact good (mem_biUnion.mpr ⟨t, ht, by simpa [bad, rare] using mem⟩)

/-- C is the feasible count and U the unrestricted weight-slice count.
    The factor lost by a cut is paid once per nonfinal piece. -/
theorem split_charge (u c u₁ c₁ u₂ c₂ loss rate : ℕ)
    (slices : u₁ * u₂ ≤ u) (keep : c ≤ loss * (c₁ * c₂))
    (price : rate * loss * c₁ ≤ u₁) :
    rate * u₂ * c ≤ u * c₂ := by
  calc
    _ ≤ rate * u₂ * (loss * (c₁ * c₂)) := Nat.mul_le_mul_left _ keep
    _ = rate * loss * c₁ * u₂ * c₂ := by ac_rfl
    _ ≤ u * c₂ := Nat.mul_le_mul_right _ ((Nat.mul_le_mul_right u₂ price).trans slices)

#print axioms common
#print axioms split_charge
end WitnessVolume
