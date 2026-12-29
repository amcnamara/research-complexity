import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace FixedArity
open Finset

/-- Dropping conditional survival coefficients from the first-violation identity.
The number of neighbors need not be bounded. -/
theorem dropWeights {I : Type} (s : Finset I) (d q : I → ℝ) (d0 q0 p δ : ℝ)
    (q0pos : 0 ≤ q0) (qpos : ∀ i ∈ s, 0 ≤ q i)
    (small : 2*δ ≤ 1) (d0lo : 1-δ ≤ d0) (d0hi : d0 ≤ 1)
    (lo : ∀ i ∈ s, 1-δ ≤ d i) (hi : ∀ i ∈ s, d i ≤ 1)
    (first : d0*q0 + ∑ i ∈ s, d i * q i = p) :
    let total := q0 + ∑ i ∈ s, q i
    total ≤ 2*p ∧ 0 ≤ total - p ∧ total - p ≤ 2*δ*p := by
  intro total
  have lower : (1-δ)*total ≤ p := by
    dsimp only [total]
    rw [mul_add, mul_sum, ← first]
    exact add_le_add (mul_le_mul_of_nonneg_right d0lo q0pos)
      (sum_le_sum fun i h => mul_le_mul_of_nonneg_right (lo i h) (qpos i h))
  have upper : p ≤ total := by
    rw [← first]
    have h : d0*q0 ≤ q0 := mul_le_of_le_one_left q0pos d0hi
    exact add_le_add h (sum_le_sum fun i h => mul_le_of_le_one_left (qpos i h) (hi i h))
  have ht : 0 ≤ total := add_nonneg q0pos (sum_nonneg qpos)
  have hd : 0 ≤ δ := by linarith
  have bound : total ≤ 2*p := by
    have a := mul_le_mul_of_nonneg_right small ht
    linarith
  refine ⟨bound, sub_nonneg.mpr upper, ?_⟩
  have b := mul_le_mul_of_nonneg_left bound hd
  linarith

end FixedArity
#print axioms FixedArity.dropWeights
