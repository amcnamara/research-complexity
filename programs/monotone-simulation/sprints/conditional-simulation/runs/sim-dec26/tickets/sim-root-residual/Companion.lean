import Std

namespace Companion

theorem positiveLift (oldChild newChild newPart : Prop) (head : Prop → Prop)
    (mon : ∀ a b, (a → b) → head a → head b)
    (up : oldChild → newChild)
    (ok : head oldChild ∨ newPart) :
    head newChild ∨ newPart := by
  rcases ok with h|h
  · exact Or.inl (mon oldChild newChild up h)
  · exact Or.inr h

theorem negativeLift (oldChild newChild newPart : Prop) (head : Prop → Prop)
    (same : newChild = oldChild) (prev : ¬head oldChild) (off : ¬ newPart) :
    ¬(head newChild ∨ newPart) := by
  rw [same]
  exact fun h => h.elim prev off

theorem translate {I X : Type} (h p : X → Prop) (shift : I → X → X)
    (x : X) (invariant : ∀ i, h (shift i x) ↔ h x)
    (avoid : ¬ h x → ∃ i, ¬ p (shift i x)) :
    h x ↔ ∀ i, h (shift i x) ∨ p (shift i x) := by
  constructor
  · exact fun hx i => Or.inl ((invariant i).mpr hx)
  · intro all
    apply Classical.byContradiction
    intro hx
    obtain ⟨i, hi⟩ := avoid ‹¬ h x›
    exact ‹¬ h x› ((invariant i).mp ((all i).resolve_right hi))

theorem extendParity {I : Type} [DecidableEq I] (used : I → Prop)
    (a : I) (outside : ¬used a) (w : I → Bool)
    (parity : (I → Bool) → Bool)
    (flip : parity (fun i => if i = a then !(w i) else w i) = !(parity w))
    (desired : Bool) :
    ∃ v : I → Bool, parity v = desired ∧ ∀ i, used i → v i = w i := by
  by_cases h : parity w = desired
  · exact ⟨w,h,fun _ _ => rfl⟩
  refine ⟨fun i => if i = a then !(w i) else w i, ?_, ?_⟩
  · rw [flip]
    cases hp : parity w <;> cases desired <;> simp_all
  · intro i hi
    have ne : i ≠ a := by
      intro e
      rw [e] at hi
      exact outside hi
    simp [ne]

theorem balance (s p largest total : Nat)
    (count : s < 2*total)
    (bound : total ≤ p * largest) : s < 2*(p*largest) := by omega

theorem orbitSlack (words fixed doubletons images added limit waste : Nat)
    (decomp : words = fixed + 2*doubletons)
    (collapse : images ≤ fixed + doubletons)
    (inc : words ≤ limit) (defect : fixed + waste ≤ limit)
    (small : 2*added ≤ waste) :
    images + added ≤ limit := by omega

theorem insideRegion {I : Type} (id : I) (pieces : I → Prop)
    (avoid : ∀ i, i ≠ id → ¬pieces i) :
    (∃ i, pieces i) ↔ pieces id := by
  constructor
  · rintro ⟨i, hi⟩
    by_cases h : i = id
    · exact h ▸ hi
    · exact False.elim (avoid i h hi)
  · exact fun h => ⟨id, h⟩

#print axioms positiveLift
#print axioms negativeLift
#print axioms translate
#print axioms extendParity
#print axioms balance
#print axioms orbitSlack
#print axioms insideRegion
end Companion
