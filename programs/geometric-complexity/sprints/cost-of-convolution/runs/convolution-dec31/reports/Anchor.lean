/- Abstract incidence step for the shared-row count.
The geometric assumptions are visible in the statement. -/
namespace ConvolutionRows

variable {Probe Lift Vertex Label : Type}

/-- Each label asks for *some* compatible point in the marked face.
    All feasible points are allowed as witnesses, including points that
    map into the interior of the negative image. -/
def incidence (marked : Label → Lift → Prop) (fits : Probe → Lift → Prop)
    (p : Probe) (i : Label) : Prop := ∃ b, marked i b ∧ fits p b

/-- For a nonempty positive sample, membership is the greatest row of
    the inclusion order. The anchor is existential, not part of the data. -/
theorem greatest_row
    (marked : Label → Lift → Prop) (fits : Probe → Lift → Prop)
    (imgAt : Lift → Vertex → Prop) (inside : Probe → Prop)
    (positive : ∃ p, inside p)
    (necessary : ∀ p, inside p → ∀ b, fits p b)
    (sufficient : ∀ p, (∀ v, ∃ b, imgAt b v ∧ fits p b) → inside p)
    (faces : ∀ v, ∃ i, (∃ b, marked i b) ∧ ∀ b, marked i b → imgAt b v)
    (p : Probe) :
    inside p ↔ ∀ p' i, incidence marked fits p' i → incidence marked fits p i := by
  constructor
  · intro h p' i hit
    obtain ⟨b, hb, _⟩ := hit
    exact ⟨b, hb, necessary p h b⟩
  · intro greatest
    obtain ⟨a, ha⟩ := positive
    apply sufficient p
    intro v
    obtain ⟨i, ⟨b, hb⟩, forces⟩ := faces v
    obtain ⟨b', hb', hp⟩ := greatest a i ⟨b, hb, necessary a ha b⟩
    exact ⟨b', forces b' hb', hp⟩

#print axioms greatest_row
end ConvolutionRows
