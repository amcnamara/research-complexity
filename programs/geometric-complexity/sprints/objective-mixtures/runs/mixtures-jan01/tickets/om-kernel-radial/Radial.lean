import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace CenteredRadial
open Finset

/-- One common shift can retain the old zero column at the very same vertex. -/
theorem project (E G T M γ : ℝ) (hE : 0 < E) (hM : γ / E ≤ M) :
    0 ≤ E⁻¹ ∧ 0 ≤ M - γ / E ∧
    G / E + M * T = E⁻¹ * (G + γ * T) + (M - γ / E) * T := by
  refine ⟨le_of_lt (inv_pos.mpr hE), sub_nonneg.mpr hM, ?_⟩
  simp only [div_eq_mul_inv]
  ring

/-- Return the full joint table with one set of deficit columns. -/
theorem reassemble {ι : Type*} [Fintype ι] (β t : ι → ℝ) (E c G T M γ : ℝ)
    (payment : G - E * c = ∑ i, β i * (t i - T))
    (scale : E * M + ∑ i, β i ≤ γ) :
    0 ≤ γ - E * M - ∑ i, β i ∧
    G + γ * T = E * (c + M * T) + (∑ i, β i * t i) +
      (γ - E * M - ∑ i, β i) * T := by
  constructor
  · linarith
  · simp only [mul_sub, sum_sub_distrib, ← sum_mul] at payment
    linear_combination payment

/-- Every normalized form is constant at the uniform mixture.
    On a line to any endpoint, every auxiliary comparison scales together. -/
theorem along (h c M T a : ℝ) :
    (1-a)*h + a*c + M*(a*T) = (1-a)*h + a*(c+M*T) := by ring

/-- Opposite strict comparisons cannot share a closed winning cell. -/
theorem opposite (u v u' v' : ℝ) (s : u < v) (t : v' < u')
    (fixed : (u ≤ v ∧ u' ≤ v') ∨ (v ≤ u ∧ v' ≤ u')) : False := by
  rcases fixed with h | h
  · exact (not_le_of_gt t) h.2
  · exact (not_le_of_gt s) h.1

#print axioms project
#print axioms reassemble
#print axioms along
#print axioms opposite
end CenteredRadial
