import Mathlib.Data.Fin.Basic

namespace ThreeMatches

abbrev Test := Fin 3 → Prop
def two (a : Test) : Prop :=
  (a 0 ∧ a 1) ∨ (a 0 ∧ a 2) ∨ (a 1 ∧ a 2)

/-- With a low final input its zero set contains a pair. If it is mixed
the induction gives all three zeroes. -/
theorem common {a b : Test} (ha : two a) (hb : two b) : ∃ i, a i ∧ b i := by
  rcases ha with h|h|h <;> rcases hb with k|k|k
  · exact ⟨0, h.1, k.1⟩
  · exact ⟨0, h.1, k.1⟩
  · exact ⟨1, h.2, k.1⟩
  · exact ⟨0, h.1, k.1⟩
  · exact ⟨0, h.1, k.1⟩
  · exact ⟨2, h.2, k.2⟩
  · exact ⟨1, h.1, k.2⟩
  · exact ⟨2, h.2, k.2⟩
  · exact ⟨1, h.1, k.1⟩

/-- At a mixed AND, every low pure input implies all three outputs
are zero by the low-row summary. For a mixed input this follows by induction. -/
theorem andStep {a b : Test} {x y : Prop}
    (left : ¬x → ∀ i, ¬(a i ∧ b i)) (right : ¬y → ∀ i, ¬(a i ∧ b i))
    (i : Fin 3) (h : a i ∧ b i) : x ∧ y := by
  by_contra bad
  exact bad ⟨by by_contra hn; exact left hn i h, by by_contra hn; exact right hn i h⟩

/-- A low final mixed OR that was high once has three high outputs
by the high-row summary. Two pairs of low inputs contradict this. -/
theorem orStep {a b : Test} {x y : Prop}
    (la : ¬x → two (fun i => ¬a i)) (lb : ¬y → two (fun i => ¬b i))
    (high : ¬x → ¬y → (∃ i, a i ∨ b i) → ∀ i, a i ∨ b i)
    (i : Fin 3) (h : a i ∨ b i) : x ∨ y := by
  by_contra bad
  have lx : ¬x := fun h => bad (Or.inl h)
  have ly : ¬y := fun h => bad (Or.inr h)
  obtain ⟨j, hj⟩ := common (la lx) (lb ly)
  exact (high lx ly ⟨i, h⟩ j).elim hj.1 hj.2

/-- Local contraction by all monotone clauses, including empty lists. -/
theorem clauses {X : Type} (A : X → Prop) (ok : X → Fin 4 → Prop) :
    (∃ x, A x ∧ ∀ j, ok x j) ↔
    ∀ (permit : Fin 4 → X → Prop),
      (∃ x, A x ∧ ∀ j, permit j x) ∨
      (∃ j x, ok x j ∧ ¬ permit j x) := by
  constructor
  · rintro ⟨x, a, all⟩ permit
    by_cases h : ∀ j, permit j x
    · exact Or.inl ⟨x, a, h⟩
    · by_contra bad
      exact h fun j => by
        by_contra hj
        exact bad (Or.inr ⟨j, x, all j, hj⟩)
  · intro h
    rcases h (fun j x => ok x j) with yes|⟨_, _, h1, h2⟩
    · exact yes
    · exact False.elim (h2 h1)

#print axioms common
#print axioms andStep
#print axioms orStep
#print axioms clauses
end ThreeMatches
