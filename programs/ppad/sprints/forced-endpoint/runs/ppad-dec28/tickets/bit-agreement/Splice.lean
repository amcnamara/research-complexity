import Std

/-! Splicing arbitrary mutually proposed endpoint pairs, as in paths.md.
The particular unrolling for short components is a separate argument. -/
namespace Splice

structure Instance (V : Type) where
  s : V → V
  p : V → V
  zero : V
  m : V → V
  n : V → V

def Edge {V : Type} (s p : V → V) (x y : V) : Prop := s x = y ∧ p y = x

def End {V : Type} (e : V → V → Prop) (x : V) : Prop :=
  ((∃ y, e x y) ∧ ¬ ∃ y, e y x) ∨ ((∃ y, e y x) ∧ ¬ ∃ y, e x y)

namespace Instance
variable {V : Type} (g : Instance V)

structure Pair (x y : V) : Prop where
  sinkIn : g.s (g.p x) = x
  sinkOut : g.p (g.s x) ≠ x
  sourceOut : g.p (g.s y) = y
  sourceIn : g.s (g.p y) ≠ y
  other : y ≠ g.zero
  forward : g.m x = y
  backward : g.n y = x

open Classical in
noncomputable def next (x : V) : V :=
  if g.Pair x (g.m x) then g.m x else g.s x

open Classical in
noncomputable def prev (y : V) : V :=
  if g.Pair (g.n y) y then g.n y else g.p y

theorem edges (x y : V) :
    Edge g.next g.prev x y ↔ Edge g.s g.p x y ∨ g.Pair x y := by
  classical
  unfold Edge next prev
  constructor
  · rintro ⟨hf, hb⟩
    split at hf
    · rename_i h
      exact Or.inr (hf ▸ h)
    split at hb
    · rename_i h
      exact Or.inr (hb ▸ h)
    exact Or.inl ⟨hf, hb⟩
  · rintro (⟨hf, hb⟩ | h)
    · have noF : ¬g.Pair x (g.m x) := by
        intro h
        exact h.sinkOut (by rw [hf, hb])
      have noB : ¬g.Pair (g.n y) y := by
        intro h
        exact h.sourceIn (by rw [hb, hf])
      rw [if_neg noF, if_neg noB]
      exact ⟨hf, hb⟩
    · rw [if_pos (show g.Pair x (g.m x) by rw [h.forward]; exact h),
          if_pos (show g.Pair (g.n y) y by rw [h.backward]; exact h)]
      exact ⟨h.forward, h.backward⟩

theorem source (h : g.p g.zero = g.zero) (k : g.s g.zero ≠ g.zero)
    (hfirst : g.p (g.s g.zero) = g.zero) :
    g.prev g.zero = g.zero ∧ g.next g.zero = g.s g.zero ∧
    g.next g.zero ≠ g.zero ∧ g.prev (g.next g.zero) = g.zero := by
  have e := (g.edges g.zero (g.s g.zero)).mpr (Or.inl ⟨rfl, hfirst⟩)
  have hp : g.prev g.zero = g.zero := by
    unfold prev
    split
    · rename_i bad
      exact False.elim (bad.other rfl)
    exact h
  exact ⟨hp, e.1, by rw [e.1]; exact k, by rw [e.1]; exact e.2⟩

theorem endpoints (x : V) :
    End (Edge g.next g.prev) x ↔
    End (Edge g.s g.p) x ∧ (¬ ∃ y, g.Pair x y) ∧ (¬ ∃ y, g.Pair y x) := by
  have paired : (∃ y, g.Pair x y) ∨ (∃ y, g.Pair y x) →
      (∃ y, Edge g.next g.prev x y) ∧ (∃ y, Edge g.next g.prev y x) := by
    rintro (⟨y, h⟩ | ⟨y, h⟩)
    · exact ⟨⟨y, (g.edges _ _).mpr (.inr h)⟩,
             ⟨g.p x, (g.edges _ _).mpr (.inl ⟨h.sinkIn, rfl⟩)⟩⟩
    · exact ⟨⟨g.s x, (g.edges _ _).mpr (.inl ⟨rfl, h.sourceOut⟩)⟩,
             ⟨y, (g.edges _ _).mpr (.inr h)⟩⟩
  by_cases h : (∃ y, g.Pair x y) ∨ (∃ y, g.Pair y x)
  · have hh := paired h
    constructor
    · rintro (⟨_, hn⟩ | ⟨_, hn⟩)
      · exact False.elim (hn hh.2)
      · exact False.elim (hn hh.1)
    · rintro ⟨_, h₁, h₂⟩
      exact False.elim (h.elim h₁ h₂)
  · have hn : ¬ ∃ y, g.Pair x y := fun a => h (.inl a)
    have hm : ¬ ∃ y, g.Pair y x := fun a => h (.inr a)
    simp only [End, g.edges, exists_or, hn, hm, or_false, not_false_eq_true, and_true]

#print axioms edges
#print axioms source
#print axioms endpoints
end Instance
end Splice
