import Std

/- A state a packages x and the used masks. paid counts present bits removed
   other than i. skip is the weight omitting i. All hypotheses are pointwise
   on one fixed dictionary. No promise on inconsistent sign vectors. -/
namespace SeedBands

structure Data (State Index Mask : Type) where
  wt : State → Nat
  yes : State → Prop
  good : State → Prop
  present : State → Index → Prop
  cleared : State → Index → Prop
  useMask : State → Index → Mask → Prop
  child : State → Mask → State
  paid : State → Index → Mask → Nat
  skip : State → Index → Nat
  gate : State → (Index → Prop) → Prop
  correct : ∀ a, gate a (fun i => ¬present a i) ↔ yes a
  positive : ∀ a N N', (∀ i, N i → N' i) → gate a N → gate a N'
  valid : ∀ a, good a → yes a
  inactive : ∀ a i, cleared a i → ¬present a i
  skipOff : ∀ a i, ¬present a i → skip a i = wt a
  skipOn : ∀ a i, present a i → skip a i + 1 = wt a
  payOff : ∀ a i b, useMask a i b → ¬present a i →
    wt (child a b) + paid a i b = wt a
  payOn : ∀ a i b, useMask a i b → present a i →
    wt (child a b) + paid a i b + 1 = wt a
  preserve : ∀ a i, good a → ¬cleared a i → ¬present a i →
    ∃ b, useMask a i b ∧ good (child a b)
  mono : ∀ a i b, useMask a i b → yes (child a b) → yes a

variable {State Index Mask : Type} (D : Data State Index Mask)

def test : Nat → State → Nat → Prop
  | 0, a, p => p ≤ D.wt a ∧ D.gate a (fun i => D.cleared a i ∨ p ≤ D.skip a i)
  | r + 1, a, p => p ≤ D.wt a ∧ D.gate a (fun i => D.cleared a i ∨
      ∃ b t, D.useMask a i b ∧ t ≤ p ∧ t ≤ D.paid a i b ∧
         test r (D.child a b) (p - t))

theorem accepts (r : Nat) (a : State) (p : Nat)
    (good : D.good a) (weight : D.wt a = p) : test D r a p := by
  induction r generalizing a p with
  | zero =>
    refine ⟨Nat.le_of_eq weight.symm, D.positive a _ _ ?_ ((D.correct a).mpr (D.valid a good))⟩
    intro i off
    exact Or.inr (Nat.le_of_eq ((D.skipOff a i off).trans weight).symm)
  | succ r ih =>
    refine ⟨Nat.le_of_eq weight.symm, D.positive a _ _ ?_ ((D.correct a).mpr (D.valid a good))⟩
    intro i off
    by_cases c : D.cleared a i
    · exact Or.inl c
    obtain ⟨b, used, survives⟩ := D.preserve a i good c off
    have h := D.payOff a i b used off
    exact Or.inr ⟨b, D.paid a i b, used, by omega, Nat.le_refl _,
      ih _ _ survives (by omega)⟩

theorem sound (r : Nat) (a : State) (p : Nat)
    (bound : D.wt a ≤ p + r) (pass : test D r a p) : D.yes a := by
  induction r generalizing a p with
  | zero =>
    apply (D.correct a).mp
    unfold test at pass
    refine D.positive a _ _ ?_ pass.2
    rintro i (c | h)
    · exact D.inactive a i c
    · intro on
      have := D.skipOn a i on
      omega
  | succ r ih =>
    by_cases yes : D.yes a
    · exact yes
    apply (D.correct a).mp
    rw [test] at pass
    refine D.positive a _ _ ?_ pass.2
    rintro i (c | ⟨b, t, used, ht, paid, next⟩)
    · exact D.inactive a i c
    · intro on
      have := D.payOn a i b used on
      exact yes (D.mono a i b used (ih _ _ (by omega) next))

#print axioms accepts
#print axioms sound
end SeedBands
