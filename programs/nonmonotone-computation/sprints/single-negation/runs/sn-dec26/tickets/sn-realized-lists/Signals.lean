import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Inputs to the substitution are already evaluated.
The second argument of tests is the mathematical second word,
so the comparison is antitone in that word. -/

namespace RealizedLists

section
variable {X : Type*} [Preorder X] {Y Z : X → Prop}
  {edge compareWords : X → X → Prop} {v : X → X}

theorem recoverWinner
    (ordered : ∀ {x x' y y'}, x ≤ x' → y' ≤ y →
      compareWords x y → compareWords x' y')
    (forward : ∀ {x y}, edge x y → compareWords x y)
    (reverse : ∀ {x y}, Z x → Y y → ¬compareWords x y)
    (valid : ∀ x, Z x → ∃ y, Y y ∧ y ≤ v x) :
    (∀ x, (∃ z, edge x z ∧ v x ≤ z) → compareWords x (v x)) ∧
    (∀ z, Z z → ¬compareWords z (v z)) := by
  constructor
  · rintro x ⟨z, hz, hv⟩
    exact ordered le_rfl hv (forward hz)
  · intro z hz h
    obtain ⟨y, hy, hv⟩ := valid z hz
    exact reverse hz hy (ordered le_rfl hv h)

theorem recoverLoser
    (ordered : ∀ {x x' y y'}, x ≤ x' → y' ≤ y →
      compareWords x y → compareWords x' y')
    (forward : ∀ {x y}, edge x y → compareWords x y)
    (reverse : ∀ {x y}, Z x → Y y → ¬compareWords x y)
    (valid : ∀ y, Y y → ∃ z, Z z ∧ v y ≤ z) :
    (∀ y, Y y → ¬compareWords (v y) y) ∧
    (∀ z, (∃ y, edge y z ∧ y ≤ v z) → compareWords (v z) z) := by
  constructor
  · intro y hy h
    obtain ⟨z, hz, hv⟩ := valid y hy
    exact reverse hz hy (ordered hv le_rfl h)
  · rintro z ⟨y, hy, hv⟩
    exact ordered hv le_rfl (forward hy)

end

/-- The diagonal at a fixed pair of addresses. -/
theorem diagonal {X : Type*} {Y Z : X → Prop} {bar : X → X}
    {compareWords : X → X → Prop}
    (matched : ∀ x, Y x → compareWords x (bar x))
    (reverse : ∀ z y, Z z → Y y → ¬compareWords z y)
    (complement : ∀ z, Z z → Y (bar z)) :
    ∀ x, Y x ∨ Z x → (compareWords x (bar x) ↔ Y x) := by
  intro x hx
  refine ⟨fun h => ?_, matched x⟩
  rcases hx with hy | hz
  · exact hy
  · exact (reverse x (bar x) hz (complement x hz) h).elim

/-- Inequality (10), with u the square root of the count of lists. -/
theorem eliminateCount {F X t u A B : ℝ} (hf : 0 ≤ F)
    (hu : u^2 = t) (sample : F ≤ A*u*X) (price : F*t^2 ≤ B*X^2) :
    F^5 ≤ A^4*B*X^6 := by
  calc
    F^5 = F^4*F := by ring
    _ ≤ (A*u*X)^4*F :=
      mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hf sample 4) hf
    _ = F*(u^2)^2*(A^4*X^4) := by ring
    _ = F*t^2*(A^4*X^4) := by rw [hu]
    _ ≤ B*X^2*(A^4*X^4) := mul_le_mul_of_nonneg_right price (by positivity)
    _ = A^4*B*X^6 := by ring

#print axioms recoverWinner
#print axioms recoverLoser
#print axioms diagonal
#print axioms eliminateCount

end RealizedLists
