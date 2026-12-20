import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace VaryBit
open Finset

/-- Summing the charge of a union over all eight alternatives. -/
theorem union (cost : Fin 8 → ℝ) (cap : ℝ) (bound : ∀ v, cost v ≤ cap) :
    ∑ v, cost v ≤ 8*cap := by
  have H := sum_le_sum (s := univ) fun v _ => bound v
  simpa using H

/-- A finite list with small total cost and small mass-to-cost
ratio cannot account for much posterior mass. -/
theorem list {J : Type} [Fintype J] (mass cost : J → ℝ)
    (f M : ℝ) (hf : 0 ≤ f) (cap : ∑ j, cost j ≤ M)
    (small : ∀ j, mass j ≤ f*cost j) :
    ∑ j, mass j ≤ f*M := by
  have H := sum_le_sum (s := univ) fun j _ => small j
  rw [← mul_sum] at H
  exact H.trans (mul_le_mul_of_nonneg_left cap hf)

/-- Extract a truncation level without uniform integrability. -/
theorem selectLevel (I : Finset ℕ) (tail wt : ℕ → ℝ)
    (C eps : ℝ) (cost : ∑ i ∈ I, tail i ≤ C)
    (large : C < eps*(∑ i ∈ I, wt i)) :
    ∃ i ∈ I, tail i < eps*wt i := by
  by_contra h
  have hg : ∀ i ∈ I, eps*wt i ≤ tail i := by
    intro i hi
    exact le_of_not_gt (fun h' => h ⟨i,hi,h'⟩)
  have hs := sum_le_sum hg
  rw [← mul_sum] at hs
  exact (not_lt.mpr (hs.trans cost)) large

#print axioms union
#print axioms list
#print axioms selectLevel
end VaryBit
