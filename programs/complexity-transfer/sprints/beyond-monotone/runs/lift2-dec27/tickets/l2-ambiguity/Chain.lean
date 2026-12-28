import Mathlib.Data.Finset.Card

/- The response may be justified by different auxiliary choices at every
   input.  We use only the resulting output bit and its disappearance
   upon adding an available pin. -/
namespace PinChain

variable {ι : Type} [DecidableEq ι]

theorem cost (limit capacity : ℕ)
    (rank : Finset ι → ℕ)
    (bit : Finset ι → ι → Prop)
    (range : ∀ s, s.card ≤ limit → rank s < capacity)
    (ordered : ∀ s i, i ∉ s → s.card < limit → rank s ≤ rank (insert i s))
    (positive : ∀ s i, i ∉ s → s.card < limit →
      rank s = rank (insert i s) → bit s i → bit (insert i s) i)
    (choose : ∀ s, s.card < limit →
      ∃ i, i ∉ s ∧ bit s i ∧ ¬bit (insert i s) i) :
    limit < capacity := by
  have climb : ∀ j : ℕ, j ≤ limit → ∃ s, s.card = j ∧ j ≤ rank s := by
    intro j
    induction j with
    | zero => exact fun _ => ⟨∅, Finset.card_empty, Nat.zero_le _⟩
    | succ j ih =>
      intro hj
      obtain ⟨s, hs, h⟩ := ih (Nat.le_of_succ_le hj)
      have lt : s.card < limit := hs.symm ▸ Nat.lt_of_succ_le hj
      obtain ⟨i, hi, yes, no⟩ := choose s lt
      have step := lt_of_le_of_ne (ordered s i hi lt)
        (fun eq => no (positive s i hi lt eq yes))
      exact ⟨insert i s, by rw [Finset.card_insert_of_not_mem hi, hs],
        Nat.succ_le_of_lt (lt_of_le_of_lt h step)⟩
  obtain ⟨s, hs, h⟩ := climb limit (le_refl _)
  exact lt_of_le_of_lt h (range s hs.le)

#print axioms cost
end PinChain
