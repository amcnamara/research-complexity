import Std

/- The two signed copies convert permissive failures into strict endpoints.
   A denotes the original names. false is minus and true is plus. -/
namespace SignedCopies

variable {A : Type} [DecidableEq A] (s : A) (S P : A → A)

def next : Bool × A → Bool × A
  | (false, x) => (true, x)
  | (true, x) =>
      if S x ≠ s ∧ P (S x) = x then (false, S x) else (true, x)

def prev : Bool × A → Bool × A
  | (true, x) => (false, x)
  | (false, x) =>
      if x ≠ s ∧ S (P x) = x then (true, P x) else (false, x)

def exactAt (w : Bool × A) : Prop :=
  w ≠ (false, s) ∧
   ((prev s S P (next s S P w) = w ∧ next s S P (prev s S P w) ≠ w) ∨
    (prev s S P (next s S P w) ≠ w ∧ next s S P (prev s S P w) = w))

theorem source :
    let z := (false, s)
    prev s S P z = z ∧ next s S P z ≠ z ∧ prev s S P (next s S P z) = z := by
  simp [prev, next]

theorem plusOut (p0 : P s = s) (s0 : S s ≠ s) (x : A) :
    prev s S P (next s S P (true, x)) = (true, x) ↔ P (S x) = x := by
  by_cases h : P (S x) = x
  · have nz : S x ≠ s := by
      intro e
      have : s = x := by rw [e, p0] at h; exact h
      exact s0 (this.symm ▸ e)
    simp [next, prev, nz, h]
  · simp [next, prev, h]

theorem minusIn (x : A) (h : x ≠ s) :
    next s S P (prev s S P (false, x)) = (false, x) ↔ S (P x) = x := by
  by_cases back : S (P x) = x <;> simp [next, prev, h, back]

theorem positive (p0 : P s = s) (s0 : S s ≠ s) (x : A) :
    exactAt s S P (true, x) ↔ P (S x) ≠ x := by
  have incoming : next s S P (prev s S P (true, x)) = (true, x) := rfl
  simp [exactAt, ne_eq, incoming, plusOut s S P p0 s0]

theorem negative (x : A) :
    exactAt s S P (false, x) ↔ x ≠ s ∧ S (P x) ≠ x := by
  have outgoing : prev s S P (next s S P (false, x)) = (false, x) := rfl
  by_cases h : x = s
  · subst x
    simp [exactAt]
  · simp [exactAt, ne_eq, outgoing, minusIn s S P x h, h]

theorem colours (p0 : P s = s) (s0 : S s ≠ s) (label : A → Bool) (bit : Bool) :
    (∃ w, exactAt s S P w ∧ label w.2 = bit) ↔
    (∃ x, (P (S x) ≠ x ∨ (x ≠ s ∧ S (P x) ≠ x)) ∧ label x = bit) := by
  constructor
  · rintro ⟨⟨tag, x⟩, hw, hb⟩
    refine ⟨x, ?_, hb⟩
    cases tag
    · exact Or.inr ((negative s S P x).mp hw)
    · exact Or.inl ((positive s S P p0 s0 x).mp hw)
  · rintro ⟨x, h | h, hb⟩
    · exact ⟨(true, x), (positive s S P p0 s0 x).mpr h, hb⟩
    · exact ⟨(false, x), (negative s S P x).mpr h, hb⟩

#print axioms source
#print axioms colours
end SignedCopies
