import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset
namespace CheckStrength

/-- Maximal score from the three moments on the sign cube. -/
theorem maximum {I : Type*} [Fintype I] (w z : I → ℝ) (s M : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : 0 < s) (bound : ∀ i, z i ≤ M)
    (one : ∑ i, w i = 1) (first : ∑ i, w i * z i = 0)
    (second : ∑ i, w i * z i ^ 2 = s ^ 2)
    (third : -3 * s ^ 3 ≤ ∑ i, w i * z i ^ 3) :
    3 * s ≤ 10 * M := by
  have h : 0 ≤ ∑ i, ((9 * M * s^2) * w i + (6 * M * s - 9 * s^2) * (w i * z i)
      + (M - 6 * s) * (w i * z i ^ 2) - w i * z i ^ 3) := by
    apply sum_nonneg
    intro i _
    have hp := mul_nonneg (mul_nonneg (hw i) (sub_nonneg.mpr (bound i))) (sq_nonneg (z i + 3*s))
    linarith only [hp]
  rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum,
    one, first, second] at h
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hs)
  linarith only [third, h]

/-- Conditional potential drop for a chosen index. Here H and S are joint
entropy and summed marginal entropies. Primes denote child expectations. -/
theorem charge {H S H' S' Hj U P Q P' Q' d f : ℝ}
    (joint : H' = H - Hj) (marginals : S' = S - Hj - U)
    (chainP : P' = P - d) (chainQ : Q' = Q - f) :
    (P + Q + S - H) - (P' + Q' + S' - H') = d + U + f := by
  linarith

#print axioms maximum
#print axioms charge
end CheckStrength
