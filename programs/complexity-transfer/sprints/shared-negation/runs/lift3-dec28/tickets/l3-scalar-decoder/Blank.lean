import Mathlib.Data.Nat.Basic

namespace Blank

/-- On a changed pure wire the blank replay preserves the high value.
A mixed wire that changes would be an earlier fall. -/
structure Wire where
  high : Prop
  test : Prop
  replay : Prop
  localQuery : Prop

def Good (w : Wire) : Prop :=
  w.high → ¬w.test → w.localQuery ∧ w.replay

theorem from_and {x y : Wire} (l : Good x) (r : Good y)
    (onP : x.high ∧ y.high) (offY : ¬(x.test ∧ y.test)) :
    (x.localQuery ∧ ¬x.test) ∨ (y.localQuery ∧ ¬y.test) := by
  by_cases h : x.test
  · have f := fun hy => offY ⟨h, hy⟩
    exact .inr ⟨(r onP.2 f).1, f⟩
  · exact .inl ⟨(l onP.1 h).1, h⟩

theorem from_or {x y : Wire} (l : Good x) (r : Good y)
    (onP : x.high ∨ y.high) (offY : ¬(x.test ∨ y.test)) :
    (x.localQuery ∨ y.localQuery) ∧ (x.replay ∨ y.replay) := by
  rcases onP with h|h
  · obtain ⟨q, a⟩ := l h (fun t => offY (.inl t))
    exact ⟨.inl q, .inl a⟩
  · obtain ⟨q, a⟩ := r h (fun t => offY (.inr t))
    exact ⟨.inr q, .inr a⟩

/-- Use a single common trace for all OR gates. The two sets of taps
are physical gate identifiers, ordered by their indices. -/
theorem readout (bit : Prop) (drops first second actual blank : ℕ → Prop)
    (existsDrop : bit → ∃ g, drops g)
    (source : ∀ g, drops g → (∀ i, i < g → ¬drops i) →
      (first g ∧ actual g) ∨ (second g ∧ blank g))
    (andLow : ¬bit → ∀ g, first g → ¬actual g)
    (orLow : ¬bit → ∀ g, second g → ¬blank g) :
    (∃ g, (first g ∧ actual g) ∨ (second g ∧ blank g)) ↔ bit := by
  constructor
  · rintro ⟨g, h|h⟩ <;> by_contra bad
    · exact andLow bad g h.1 h.2
    · exact orLow bad g h.1 h.2
  · intro b
    classical
    obtain ⟨g, fall⟩ := existsDrop b
    induction g using Nat.strongRecOn with
    | ind g ih =>
      by_cases h : ∃ i, i < g ∧ drops i
      · obtain ⟨i, hlt, d⟩ := h
        exact ih i hlt d
      · exact ⟨g, source g fall (fun i lt f => h ⟨i, lt, f⟩)⟩

#print axioms from_and
#print axioms from_or
#print axioms readout

end Blank
