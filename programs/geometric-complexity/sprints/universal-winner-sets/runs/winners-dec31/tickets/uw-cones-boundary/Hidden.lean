import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Hidden

/-- An affine traversal of the hidden segment over a physical subedge
always gives the same normalized direction in the new coordinates. -/
theorem pinned (x y a c h₀ h₁ : ℝ) (rise : h₀ < h₁) :
    ((x + (c + a*h₁) * (y-x)) - (x + (c + a*h₀) * (y-x))) /
      (h₁-h₀) = a * (y-x) := by
  rw [div_eq_iff (sub_ne_zero.mpr rise.ne')]
  ring

/-- Strict positivity of every orientation is forced on the longest
face when all used cycle entries are signed units. -/
theorem longest {I : Type} (U : Finset I) (w : I → ℤ) (m : ℕ)
    (length : #U ≤ m) (unit : ∀ i ∈ U, w i ≤ 1) :
    (∑ i ∈ U, w i) ≤ m ∧
    ((∑ i ∈ U, w i) = m ↔ #U = m ∧ ∀ i ∈ U, w i = 1) := by
  have bound : (∑ i ∈ U, w i) ≤ (#U : ℤ) := by
    simpa using (sum_le_sum unit : (∑ i ∈ U, w i) ≤ ∑ _i ∈ U, (1 : ℤ))
  have card : (#U : ℤ) ≤ (m : ℤ) := by exact_mod_cast length
  refine ⟨bound.trans card, ?_⟩
  constructor
  · intro eq
    have tight : (#U : ℤ) = (m : ℤ) := le_antisymm card (eq ▸ bound)
    refine ⟨by exact_mod_cast tight, ?_⟩
    intro i hi
    by_contra bad
    have less : (∑ j ∈ U, w j) < ∑ _j ∈ U, (1 : ℤ) :=
      sum_lt_sum unit ⟨i, hi, lt_of_le_of_ne (unit i hi) bad⟩
    simp only [sum_const, nsmul_eq_mul, mul_one] at less
    linarith
  · rintro ⟨e,f⟩
    rw [sum_congr rfl f]
    simp [e]

#print axioms pinned
#print axioms longest
end Hidden
