import Mathlib.Data.Set.Basic

namespace PricedComponents

/-- Exact contraction of a two-column permission pair in series,
expressed as a zero constraint on its private coordinate. -/
theorem pair (x y c : Bool) :
    (∃ a b : Bool, (a = true → x = true) ∧ (b = true → y = true) ∧
      (a ^^ b) = false ∧ b = c) ↔
        (c = true → x = true ∧ y = true) := by
  constructor
  · rintro ⟨a,b,ha,hb,h,rfl⟩
    cases a <;> cases b <;> simp_all
  · intro h
    exact ⟨c,c,fun hc => (h hc).1,fun hc => (h hc).2,by cases c <;> rfl,rfl⟩

/-- At a failed word, opening one wire in summand j succeeds.
Every monotone extension then has the same answer as summand j.
No bound on the number of summands is needed. -/
theorem release {I W : Type} [Preorder W] (C : I → W → Prop)
    (mono : ∀ i, Monotone (C i)) {x z : W} {j : I}
    (fails : ¬ ∀ i, C i x) (repairs : ∀ i, C i z)
    (unchanged : ∀ i, i ≠ j → C i z → C i x) :
    (¬ C j x) ∧ (∀ i, i ≠ j → C i x) ∧
      ∀ y, x ≤ y → ((∀ i, C i y) ↔ C j y) := by
  have good : ∀ i, i ≠ j → C i x := fun i h => unchanged i h (repairs i)
  refine ⟨fun h => fails ?_, good, ?_⟩
  · intro i
    by_cases e : i = j
    · exact e.symm ▸ h
    · exact good i e
  · intro y h
    refine ⟨fun a => a j, ?_⟩
    intro a i
    by_cases e : i = j
    · exact e.symm ▸ a
    · exact mono i h (good i e)

/-- The hard slice may be partially removed. Wrap the two monotone
filter outputs around the component answer on surviving words. -/
theorem wrap {W : Type} (F A B H : W → Prop)
    (lo : ∀ w, A w → F w) (hi : ∀ w, F w → B w)
    (agree : ∀ w, ¬ A w → B w → (H w ↔ F w)) :
    ∀ w, (A w ∨ (B w ∧ H w)) ↔ F w := by
  intro w
  by_cases h : A w
  · exact iff_of_true (Or.inl h) (lo w h)
  · constructor
    · rintro (a | ⟨b,u⟩)
      · exact (h a).elim
      · exact (agree w h b).mp u
    · intro f
      exact Or.inr ⟨hi w f,(agree w h (hi w f)).mpr f⟩

#print axioms pair
#print axioms release
#print axioms wrap
end PricedComponents
