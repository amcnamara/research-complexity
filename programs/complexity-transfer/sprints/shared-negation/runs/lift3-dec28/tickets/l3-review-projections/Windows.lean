import Mathlib.Data.Finset.Card

/-! A bounded local circuit can use one global Hamming interval.
Keep exterior mass fixed and permit repeated deletions of a local bit.
The two rails for each deleted input need only bound the literal in
the direction determined by the correct answer. -/
namespace ProjectionCheck

variable {α : Type} [DecidableEq α]

structure Test (α : Type) where
  answer : Finset α → Prop
  upward : ∀ x y, x ⊆ y → answer x → answer y
  rails : Finset α → (α → Prop) → Prop
  correct : ∀ x, rails x (fun i => i ∉ x) ↔ answer x
  increase : ∀ x p q, (∀ i, p i → q i) → rails x p → rails x q

variable (t : Test α) (base ext : Nat)

def step : Nat → Finset α → Prop
  | 0, x => base ≤ ext + x.card
  | r+1, x => base + (r+1) ≤ ext + x.card ∨
      (base ≤ ext + x.card ∧
       t.rails x (fun i => step r (x.erase i)))

theorem clipped (r : Nat) (x : Finset α) :
    step t base ext r x ↔
      base + r ≤ ext + x.card ∨ (base ≤ ext + x.card ∧ t.answer x) := by
  induction r generalizing x with
  | zero => simp [step]; exact fun h _ => h
  | succ r ih =>
    rw [step]
    constructor
    · rintro (high | ⟨lo, pass⟩)
      · exact Or.inl high
      by_cases high : base + (r+1) ≤ ext + x.card
      · exact Or.inl high
      right
      refine ⟨lo, ?_⟩
      by_cases bad : t.answer x
      · exact bad
      exfalso
      apply bad
      apply (t.correct x).mp
      refine t.increase _ _ _ ?_ pass
      intro i child mem
      rcases (ih (x.erase i)).mp child with h | ⟨_, h⟩
      · rw [Finset.card_erase_of_mem mem] at h
        have := Finset.card_pos.mpr ⟨i, mem⟩
        omega
      · exact bad (t.upward _ _ (Finset.erase_subset i x) h)
    · rintro (high | ⟨lo, yes⟩)
      · exact Or.inl high
      right
      refine ⟨lo, t.increase _ _ _ ?_ ((t.correct x).mpr yes)⟩
      intro i absent
      rw [Finset.erase_eq_of_not_mem absent]
      exact (ih x).mpr (.inr ⟨lo, yes⟩)

theorem window (r : Nat) (x : Finset α)
    (lo : base ≤ ext + x.card) (hi : ext + x.card < base + r) :
    step t base ext r x ↔ t.answer x := by
  rw [clipped]
  simp [lo, Nat.not_le.mpr hi]

/-- One OR over the possible threshold indices. Its first input bank
is shared by all local tests. -/
theorem shifted (p lower count r : Nat) (bound : lower ≤ p) :
    (∃ j ≤ p, lower ≤ j ∧ j+r ≤ count) ↔ lower+r ≤ count := by
  constructor
  · rintro ⟨j, _, h, h'⟩
    omega
  · exact fun h => ⟨lower, bound, le_rfl, h⟩

#print axioms clipped
#print axioms window
#print axioms shifted
end ProjectionCheck
