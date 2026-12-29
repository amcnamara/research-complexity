import Mathlib.Data.Nat.Basic

namespace Mixed

/-- On a live cut the single-bin test must pass only at the exact index. -/
theorem hit (R j : ℕ) (answer : Prop) :
    j ≤ R ∧ ¬(j ≤ R ∧ (j + 1 ≤ R ∨ answer)) ↔ j = R ∧ ¬answer := by
  constructor
  · rintro ⟨live, bad⟩
    have h : ¬j+1 ≤ R := fun t => bad ⟨live, .inl t⟩
    exact ⟨by omega, fun t => bad ⟨live, .inr t⟩⟩
  · rintro ⟨rfl, no⟩
    exact ⟨le_rfl, fun h => h.2.elim (by omega) no⟩

/-- A whole bin of violated tests forces the comparison low.
    Both comparisons with the bin are expressed as increasing cuts. -/
theorem bin (A B lo width : ℕ)
    (inside : lo ≤ A) (upper : A < lo + width) (gap : B + width ≤ A) :
    lo ≤ A ∧ ¬lo ≤ B := by omega

/-- Pointwise lower bound on the excess forced by three cell
    incidences, with two distinct independent surviving pairs. -/
theorem localCharge (dim codim : ℕ)
    (h : dim + codim = 4) (a : 1 ≤ dim) (b : 2 ≤ codim) :
    dim = 1 ∨ (1 ≤ dim-1 ∧ 1 ≤ codim-1) := by omega

#print axioms hit
#print axioms bin
#print axioms localCharge
end Mixed
