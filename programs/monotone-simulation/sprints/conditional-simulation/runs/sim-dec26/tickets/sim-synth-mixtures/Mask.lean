import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace Mask
open Finset

/-- Resolve some stars without spoiling the selected term. Earlier
    falsified terms stay falsified. This concerns the ordered scan. -/
def openTerm {E : Type} (f : E → Option Bool)
    (a : Bool) (s : Finset E) : Prop := ∀ e ∈ s, f e = none ∨ f e = some a

theorem first {E : Type} (f g : E → Option Bool) (a : Bool)
    (term : ℕ → Finset E) (k : ℕ)
    (ext : ∀ e b, f e = some b → g e = some b)
    (before : ∀ i < k, ¬ openTerm f a (term i))
    (selected : openTerm f a (term k))
    (safe : ∀ e ∈ term k, f e = none → g e = none ∨ g e = some a) :
    (∀ i < k, ¬ openTerm g a (term i)) ∧ openTerm g a (term k) := by
  constructor
  · intro i hi h
    apply before i hi
    intro e he
    cases hf : f e with
    | none => exact Or.inl rfl
    | some b =>
      have hh := h e he
      rw [ext e b hf] at hh
      exact hh
  · intro e he
    rcases selected e he with h | h
    · exact safe e he h
    · exact Or.inr (ext e a h)

/-- A record specifies the image restriction, visit and marked positions.
    All sources of one record may differ on the overwritten entries. -/
theorem charge {X Y S : Type} [Fintype X] [Fintype Y] [Fintype S]
    [DecidableEq Y] (mass : S → X → ℝ) (image : S → X → Y)
    (bound : Y → ℝ) (allow : S → Y → ℝ)
    (fiber : ∀ s y, (∑ x, if image s x = y then mass s x else 0) ≤ allow s y)
    (incidence : ∀ y, (∑ s, allow s y) ≤ bound y) :
    (∑ s, ∑ x, mass s x) ≤ ∑ y, bound y := by
  calc
    _ = ∑ s, ∑ y, ∑ x, if image s x = y then mass s x else 0 := by
      apply sum_congr rfl
      intro s _
      rw [sum_comm]
      simp
    _ ≤ ∑ s, ∑ y, allow s y :=
      sum_le_sum fun s _ => sum_le_sum fun y _ => fiber s y
    _ ≤ _ := by
      rw [sum_comm]
      exact sum_le_sum fun y _ => incidence y

#print axioms first
#print axioms charge
end Mask
