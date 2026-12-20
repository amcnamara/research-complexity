import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BoundaryCheck
open Finset

/-- One primitive per word. A directed pair of colorings picks a
balanced set without controlling each individual color count. -/
theorem primitive {I C G : Type*} [AddCommGroup G] [DecidableEq C]
    (s : Finset I) (a b : I → C) (next : C → C)
    (h : ∀ i, b i = a i ∨ b i = next (a i))
    (z step : I → C → G)
    (hd : ∀ i c, z i (next c) - z i c = step i c) :
    (∑ i ∈ s, z i (b i)) - (∑ i ∈ s, z i (a i)) =
      ∑ i ∈ s with b i ≠ a i, step i (a i) := by
  rw [← sum_sub_distrib, sum_filter]
  apply sum_congr rfl
  intro i _
  by_cases eq : b i = a i
  · simp [eq]
  · rw [if_pos eq, (h i).resolve_left eq, hd]

/-- Uniform random injection into sites. Distinct designated sets have
disjoint outsider atoms in one probability law. -/
theorem charge {S : Type*} (s : Finset S) (p : S → ℝ) (c : ℝ) (hc : 0 ≤ c)
    (hp : ∑ i ∈ s, p i ≤ 1) : (∑ i ∈ s, c * p i) ≤ c := by
  rw [← mul_sum]
  exact (mul_le_mul_of_nonneg_left hp hc).trans_eq (mul_one c)

/-- Exact cancellation of a center of arbitrary magnitude in one
coordinate, valid for either sign of the measurement square. -/
theorem cancel {I : Type*} (s : Finset I) (x d : I → ℝ) (c : ℝ)
    (h : ∑ i ∈ s, d i = 0) :
    (∑ i ∈ s, ((x i + d i)^2 - (x i)^2)) =
    (∑ i ∈ s, d i * (2 * (x i-c) + d i)) := by
  have hh : (∑ i ∈ s, 2*c*d i) = 0 := by rw [← mul_sum, h, mul_zero]
  conv => rhs; rw [← add_zero (∑ i ∈ s, d i * (2*(x i-c) + d i)), ← hh,
    ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

#print axioms primitive
#print axioms charge
#print axioms cancel
end BoundaryCheck
