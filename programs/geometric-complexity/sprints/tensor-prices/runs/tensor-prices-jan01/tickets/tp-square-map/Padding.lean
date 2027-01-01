import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutputPadding
open Finset

/-- The four gated lists have exactly the desired total squared length. -/
theorem gates (u a f g : ℝ) (hu : u = 0 ∨ u = 1) (ha : a = 0 ∨ a = 1) :
    ((1-u)*(1-a))^2*f + ((1-u)*a)^2 + u^2 + (u*g)^2 =
    (1-u)*((1-a)*f+a)+u*(1+g^2) := by
  rcases hu with hu | hu <;> rcases ha with ha | ha <;> subst u a <;> ring

/-- Interaction within the positive branch and across the gate bit. -/
theorem interactions (g : ℝ) (pos : 0 < g) :
    0 < (1+g)*(1+16*g) - (1+4*g)*(1+4*g) ∧
    0 < 1*(1+4*g) - 1*(1+g) := by
  constructor <;> nlinarith

theorem tensor_norm {I J : Type} [Fintype I] [Fintype J] (v : I → ℝ) (w : J → ℝ) :
    (∑ i, ∑ j, (v i * w j)^2) = (∑ i, v i ^ 2) * (∑ j, w j ^ 2) := by
  rw [sum_mul]
  simp only [mul_pow, mul_sum]

/-- A coordinate of an arbitrary addressed readout is supported on one
payload argument at a time. Its two-block contraction vanishes. -/
theorem addressed {I J : Type} [Fintype I] [Fintype J]
    (x p u : I → ℝ) (y q v : J → ℝ)
    (hx : ∑ i, x i * p i = 0) (hy : ∑ j, y j * q j = 0) :
    (∑ i, ∑ j, x i * y j * (u i * q j + p i * v j)) = 0 := by
  calc
    _ = (∑ i, x i * u i) * (∑ j, y j * q j) +
        (∑ i, x i * p i) * (∑ j, y j * v j) := by
      rw [sum_mul, sum_mul, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => ?_
      rw [mul_sum, mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun _ _ => by ring
    _ = 0 := by rw [hx, hy, zero_mul, mul_zero, add_zero]

#print axioms gates
#print axioms interactions
#print axioms tensor_norm
#print axioms addressed
end OutputPadding
