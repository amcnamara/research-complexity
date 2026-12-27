import Std

/-!
Algebra of possible splits in splits.md. Occurrences are indexed separately:
two exceptional contacts can have the same row, and a fixed contact can
already supply that row. Nothing assumes the splits are globally realizable.
-/

namespace FourContacts

theorem exceptional_sizes {k p d : Nat} (multiple : 2 ≤ k)
    (subset : k ≤ p) (edges : k ≤ d) (bound : d ≤ 3) :
    (k = p ∨ k = d) ↔
    ((k = 2 ∧ d = 2) ∨ (k = 3 ∧ d = 3) ∨ (k = 2 ∧ p = 2 ∧ d = 3)) := by
  omega

theorem part_row {j k p d : Nat} (part : j < k)
    (subset : k ≤ p) (edges : k ≤ d) : j < p ∧ j < d := by
  omega

variable {Row Op : Type}

def observed (fixed : Row → Prop) (exceptional : Op → Prop) (tag : Op → Row)
    (ordinary : Row) (kept : Op → Prop) (r : Row) :=
  fixed r ∨ (∃ x, exceptional x ∧ kept x ∧ tag x = r) ∨
    (∃ x, exceptional x ∧ ¬ kept x) ∧ r = ordinary

def passes (fixed : Row → Prop) (exceptional : Op → Prop) (tag : Op → Row)
    (ordinary : Row) :=
  ∀ x, exceptional x → fixed (tag x) ∧ fixed ordinary

variable {fixed : Row → Prop} {exceptional : Op → Prop}
  {tag : Op → Row} {ordinary : Row}

theorem constant_support (h : passes fixed exceptional tag ordinary)
    (s : Op → Prop) (r : Row) :
    observed fixed exceptional tag ordinary s r ↔ fixed r := by
  constructor
  · rintro (hr | ⟨x, hx, _, rfl⟩ | ⟨⟨x, hx, _⟩, rfl⟩)
    · exact hr
    · exact (h x hx).1
    · exact (h x hx).2
  · exact Or.inl

theorem criterion (different : ∀ x, exceptional x → tag x ≠ ordinary) :
    passes fixed exceptional tag ordinary ↔
    ∀ (s : Op → Prop) r, observed fixed exceptional tag ordinary s r ↔
      observed fixed exceptional tag ordinary (fun _ => True) r := by
  constructor
  · intro h s r
    exact (constant_support h s r).trans (constant_support h _ r).symm
  · intro agree x hx
    constructor
    · have present : observed fixed exceptional tag ordinary (fun _ => True) (tag x) :=
        Or.inr (Or.inl ⟨x, hx, trivial, rfl⟩)
      rcases (agree (fun _ => False) _).mpr present with h | ⟨_, _, h, _⟩ | ⟨_, h⟩
      · exact h
      · exact h.elim
      · exact (different x hx h).elim
    · have produced : observed fixed exceptional tag ordinary (fun _ => False) ordinary :=
        Or.inr (Or.inr ⟨⟨x, hx, id⟩, rfl⟩)
      rcases (agree (fun _ => False) _).mp produced with h | ⟨y, hy, _, h⟩ | ⟨⟨_, _, h⟩, _⟩
      · exact h
      · exact (different y hy h).elim
      · exact (h trivial).elim

theorem persists (h : passes fixed exceptional tag ordinary)
    (fixed' : Row → Prop) (exceptional' : Op → Prop)
    (retain : ∀ r, fixed r → fixed' r)
    (shrink : ∀ x, exceptional' x → exceptional x) :
    passes fixed' exceptional' tag ordinary := by
  intro x hx
  have both := h x (shrink x hx)
  exact ⟨retain _ both.1, retain _ both.2⟩

end FourContacts

#print axioms FourContacts.exceptional_sizes
#print axioms FourContacts.part_row
#print axioms FourContacts.criterion
#print axioms FourContacts.persists
