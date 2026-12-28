import Std

namespace Payload

variable {R : Type}

/-- Successor test iterated in parallel, with every terminal row exempt. -/
def kept (rows terminal : R → Prop) (compatible : R → R → Prop) :
    Nat → R → Prop
  | 0 => rows
  | j+1 => fun a => kept rows terminal compatible j a ∧
      (terminal a ∨ ∃ b, compatible a b ∧ kept rows terminal compatible j b)

/-- Each row of an arbitrary given finite history survives every round.
    The premise includes the last row and also covers an empty history. -/
theorem survives {rows terminal : R → Prop} {edge : R → R → Prop}
    {n : Nat} (v : Nat → R) (inside : ∀ i, i < n → rows (v i))
    (next : ∀ i, i < n → terminal (v i) ∨ (i+1 < n ∧ edge (v i) (v (i+1))))
    (j : Nat) : ∀ i, i < n → kept rows terminal edge j (v i) := by
  induction j with
  | zero => exact inside
  | succ j ih =>
    intro i h
    refine ⟨ih i h, ?_⟩
    rcases next i h with last | ⟨step, compatible⟩
    · exact Or.inl last
    · exact Or.inr ⟨v (i+1), compatible, ih _ step⟩

theorem subset {rows terminal : R → Prop} {edge : R → R → Prop}
    {j : Nat} {a : R} (h : kept rows terminal edge j a) : rows a := by
  induction j with
  | zero => exact h
  | succ _ ih => exact ih h.1

/-- A record contains the read key needed for reconstruction before
    resolving any link. The two sets of available keys agree. -/
theorem keys {D K : Type} (rows : R → Prop) (encode : R → D)
    (key : R → K) (readKey : D → K)
    (same : ∀ a, rows a → readKey (encode a) = key a) (k : K) :
    (∃ d, (∃ a, rows a ∧ encode a = d) ∧ readKey d = k) ↔
    (∃ a, rows a ∧ key a = k) := by
  constructor
  · rintro ⟨_, ⟨a, ha, rfl⟩, h⟩
    exact ⟨a, ha, (same a ha).symm.trans h⟩
  · rintro ⟨a, ha, h⟩
    exact ⟨encode a, ⟨a, ha, rfl⟩, (same a ha).trans h⟩

#print axioms survives
#print axioms subset
#print axioms keys

end Payload
