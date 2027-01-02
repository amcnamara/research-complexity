import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace CanonicalCore

/-- The common core contributes zero on one hit with either choice
    of the extra literal. On zero hits it pays the complement. -/
theorem core (j l : ℝ) (hj : j = 0 ∨ j = 1) (hl : l = 0 ∨ l = 1) :
    (j+l-1)*(j+l-2)/2 = (1-j)*(1-l) := by
  rcases hj with rfl | rfl <;> rcases hl with rfl | rfl <;> norm_num

/-- Interpolation can ignore a small fraction of a Boolean cube.
    We use a reproducing sum (the truncated Walsh kernel in the
    application) with weights bounded by D divided by the volume. -/
theorem trimmed {ι : Type*} [DecidableEq ι] (s bad : Finset ι) (p w : ι → ℝ)
    (U B D : ℝ) (hU : 0 ≤ U) (hB : 0 ≤ B)
    (cover : ∀ i ∈ s, |p i| ≤ U)
    (good : ∀ i ∈ s, i ∉ bad → |p i| ≤ B)
    (norm : ∑ i ∈ s, |w i| ≤ D)
    (thin : ∑ i ∈ s, (if i ∈ bad then |w i| else 0) ≤ 1/2)
    (repr : U = ∑ i ∈ s, w i * p i) :
    U ≤ 2*D*B := by
  classical
  have each : ∀ i ∈ s, w i * p i ≤
      |w i| * B + (if i ∈ bad then |w i| else 0) * U := by
    intro i hi
    apply (le_abs_self _).trans
    rw [abs_mul]
    by_cases h : i ∈ bad
    · rw [if_pos h]
      exact (mul_le_mul_of_nonneg_left (cover i hi) (abs_nonneg _)).trans
        (le_add_of_nonneg_left (mul_nonneg (abs_nonneg _) hB))
    · rw [if_neg h, zero_mul, add_zero]
      exact mul_le_mul_of_nonneg_left (good i hi h) (abs_nonneg _)
  have hsum := Finset.sum_le_sum each
  rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul] at hsum
  linarith only [repr, hsum, mul_le_mul_of_nonneg_right thin hU,
    mul_le_mul_of_nonneg_right norm hB]

/-- On a strict pair use maxima separately for different products.
    No common maximizing tie is presumed. -/
theorem price {ι : Type*} (s : Finset ι) (a b q : ι → ℝ)
    (cap : ℝ) (hq : ∀ i ∈ s, 0 ≤ q i)
    (dom : ∀ i ∈ s, a i ≤ b i)
    (hb : ∀ i ∈ s, b i * q i ≤ cap) :
    ∑ i ∈ s, a i * q i ≤ (s.card : ℝ)*cap := by
  have h : ∀ i ∈ s, a i*q i ≤ cap :=
    fun i hi => (mul_le_mul_of_nonneg_right (dom i hi) (hq i hi)).trans (hb i hi)
  simpa using Finset.sum_le_sum h

#print axioms core
#print axioms trimmed
#print axioms price
end CanonicalCore
