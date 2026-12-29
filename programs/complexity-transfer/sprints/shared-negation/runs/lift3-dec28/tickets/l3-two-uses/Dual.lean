import Mathlib.Data.Finset.Basic

namespace MenuDual

/-- Abstract parity over the visited rows by its response to flipping one bit.
    Under complementation the absence of an even choice is witnessed by
    an empty complemented menu or by prohibitions forcing an odd assignment. -/
theorem dual {Row : Type} [DecidableEq Row] (z : Row → Bool → Prop)
    (parity : (Row → Bool) → Bool)
    (toggle : ∀ b i, parity (Function.update b i (!b i)) = !(parity b)) :
    (¬ ∃ b, (∀ i, ¬ z i (b i)) ∧ parity b = false) ↔
      (∃ i, z i false ∧ z i true) ∨
      ∃ b, parity b = true ∧ ∀ i, z i (!b i) := by
  classical
  constructor
  · intro noEven
    by_cases full : ∃ i, z i false ∧ z i true
    · exact Or.inl full
    right
    have available (i : Row) : ∃ a, ¬ z i a := by
      by_cases h : z i false
      · exact ⟨true, fun ht => full ⟨i, h, ht⟩⟩
      exact ⟨false, h⟩
    let b (i : Row) := Classical.choose (available i)
    have allowed : ∀ i, ¬ z i (b i) := fun i => Classical.choose_spec (available i)
    have odd : parity b = true := by
      cases h : parity b with
      | false => exact (noEven ⟨b, allowed, h⟩).elim
      | true => rfl
    refine ⟨b, odd, ?_⟩
    intro i
    by_contra h
    apply noEven
    refine ⟨Function.update b i (!b i), ?_, by rw [toggle, odd]; rfl⟩
    intro j
    by_cases eq : j = i
    · subst j
      rw [Function.update_self]
      exact h
    rw [Function.update_of_ne eq]
    exact allowed j
  · rintro (⟨i, hz, ho⟩ | ⟨b, odd, forbid⟩) ⟨a, ha, even⟩
    · apply ha i
      cases a i
      · exact hz
      exact ho
    have eq : a = b := by
      funext i
      by_contra ne
      have diff : a i = !(b i) := by
        revert ne
        cases a i <;> cases b i <;> decide
      apply ha i
      rw [diff]
      exact forbid i
    rw [eq, odd] at even
    contradiction

#print axioms dual

end MenuDual
