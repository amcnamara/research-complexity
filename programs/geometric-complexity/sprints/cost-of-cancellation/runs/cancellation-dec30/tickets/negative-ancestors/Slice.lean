import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Terminal slice for a support sum that is linear on the closed apex cone. -/
namespace AncestorSlice

variable {V Z : Type} [Add V]

/-- C is characterized by its supports. R contains the translated base, and
    satisfies the tight support inequalities of the apex cone. -/
theorem terminal (C : V → Prop) (R : ℝ → V → Prop) (h : Z → ℝ)
    (eval : Z → V → ℝ) (q : V) (r : ℝ)
    (add : ∀ z x, eval z (x + q) = eval z x + eval z q)
    (sep : ∀ x, (∀ z, eval z x ≤ h z) → C x)
    (inc : ∀ x, C x → R r (x + q))
    (bound : ∀ z a y, R a y → h z * a + eval z y ≤ h z + h z * r + eval z q)
    (x : V) : R r (x + q) ↔ C x := by
  constructor
  · intro hx
    apply sep
    intro z
    have hz := bound z r (x + q) hx
    rw [add] at hz
    linarith
  · exact inc x

/-- The first coordinate is the dropped constant of the centered square.
    Equality includes all bit completions attaining zero discrepancy. -/
theorem register (s u v : ℝ) :
    0 - 2*s*(u-v) - (u-v)^2 ≤ s^2 ∧
    (0 - 2*s*(u-v) - (u-v)^2 = s^2 ↔ s+u=v) := by
  have identity : 0 - 2*s*(u-v) - (u-v)^2 = s^2 - (s+u-v)^2 := by
    ring
  rw [identity]
  constructor
  · linarith [sq_nonneg (s+u-v)]
  · rw [sub_eq_self, sq_eq_zero_iff, sub_eq_zero]

#print axioms terminal
#print axioms register
end AncestorSlice
