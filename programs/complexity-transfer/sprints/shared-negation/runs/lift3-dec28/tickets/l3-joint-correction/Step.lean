import Mathlib.Tactic

namespace JointCorrection.Step

/-- Two separate positive assertions, either may be absent. -/
structure Signs where
  yes : Prop
  no : Prop

def Safe (a : Signs) (v : Prop) := (a.yes → v) ∧ (a.no → ¬v)
def Full (a : Signs) (v : Prop) := (a.yes ↔ v) ∧ (a.no ↔ ¬v)

variable {t : ℕ} (v d : Fin t → Signs) (q : Signs)

/-- Positive expression for the product of the hidden bit and an image bit.
    Only the local observations and an already computed image are read. -/
def product : Signs :=
  ⟨(∃ i, (v i).yes ∧ (d i).yes) ∧ q.yes,
    (∃ i, (v i).yes ∧ (d i).no) ∨ q.no⟩

theorem sound (actual : Fin t → Prop) (c y : Prop)
    (sv : ∀ i, Safe (v i) (actual i))
    (sd : ∀ i, Safe (d i) (c ∧ actual i))
    (sq : Safe q y) : Safe (product v d q) (c ∧ y) := by
  constructor
  · rintro ⟨⟨i,_,hit⟩,one⟩
    exact ⟨((sd i).1 hit).1, sq.1 one⟩
  · rintro (⟨i,bit,miss⟩ | zero) truth
    · exact (sd i).2 miss ⟨truth.1,(sv i).1 bit⟩
    · exact sq.2 zero truth.2

/-- A linear image of the zero direction vanishes. No selector witness
    for that direction is required for completeness. -/
theorem complete (actual : Fin t → Prop) (c y : Prop)
    (nonzero : y → ∃ i, actual i)
    (fv : ∀ i, Full (v i) (actual i))
    (fd : ∀ i, Full (d i) (c ∧ actual i))
    (fq : Full q y) : Full (product v d q) (c ∧ y) := by
  have h := sound v d q actual c y
    (fun i => ⟨(fv i).1.mp,(fv i).2.mp⟩)
    (fun i => ⟨(fd i).1.mp,(fd i).2.mp⟩) ⟨fq.1.mp,fq.2.mp⟩
  refine ⟨⟨h.1,?_⟩,⟨h.2,?_⟩⟩
  · rintro ⟨a,b⟩
    obtain ⟨i,e⟩ := nonzero b
    exact ⟨⟨i,(fv i).1.mpr e,(fd i).1.mpr ⟨a,e⟩⟩,fq.1.mpr b⟩
  · intro bad
    by_cases hy : y
    · obtain ⟨i,e⟩ := nonzero hy
      exact Or.inl ⟨i,(fv i).1.mpr e,(fd i).2.mpr (fun z => bad ⟨z.1,hy⟩)⟩
    · exact Or.inr (fq.2.mpr hy)

#print axioms sound
#print axioms complete
end JointCorrection.Step
