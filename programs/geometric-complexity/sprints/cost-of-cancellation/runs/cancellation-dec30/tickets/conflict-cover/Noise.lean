import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConflictNoise

open Finset

/-- K already includes the two sampling probabilities.
The second premise applies the moment identity to each fixed column evaluation.
No polynomial condition on the row support is required. -/
theorem pairing {I J : Type} [Fintype I] [Fintype J]
    (K : I → J → ℝ) (μ : I → ℝ) (ν : J → ℝ)
    (support : I → ℝ) (score : I → J → ℝ) (smoothed : J → ℝ)
    (marginal : ∀ i, ∑ j, K i j = μ i)
    (moment : ∀ j, ∑ i, K i j * score i j = ν j * smoothed j) :
    ∑ i, ∑ j, K i j * (support i - score i j) =
      (∑ i, μ i * support i) - ∑ j, ν j * smoothed j := by
  simp_rw [mul_sub, sum_sub_distrib]
  congr 1
  · simp_rw [← sum_mul, marginal]
  · rw [sum_comm]
    simp_rw [moment]

/-- The forward high support cancels the reverse row constant.
Only the lost part of the low optimizer score on this slot remains. -/
theorem crossed (pLow pHigh aLow aHigh attenuation score forward reverse : ℝ)
    (f : forward = (pLow + aLow) - (pHigh + aHigh))
    (r : reverse = aHigh - (aLow - (1-attenuation)*score)) :
    forward + reverse = pLow - pHigh + (1-attenuation)*score := by
  linarith

/-- Low directional scores on individual slots can have either sign. -/
theorem aggregate {I : Type} [Fintype I]
    (S : I → ℝ) (W loss gap err : ℝ)
    (total : ∑ i, S i = W)
    (each : ∀ i, gap ≤ loss * S i + err) :
    (Fintype.card I : ℝ) * gap ≤ loss * W + (Fintype.card I : ℝ) * err := by
  have h := sum_le_sum (s := univ) (fun i _ => each i)
  rw [sum_add_distrib, ← mul_sum, total] at h
  simpa using h

theorem margin (m θ : ℝ) (hm : 0 ≤ m) (hθ : θ ≤ 1/64) :
    m/32 ≤ (1-θ)^2 * (15*m/16) - 7*m/8 := by
  have h : (31:ℝ)/32 ≤ (1-θ)^2 := by nlinarith [sq_nonneg θ]
  linarith [mul_le_mul_of_nonneg_right h hm]

theorem trade (n W θ s e : ℝ) (hW : 0 ≤ W)
    (small : θ * W ≤ n/256)
    (bound : n/32 ≤ (1 - ((1-θ)^2)^2) * W + s*e) :
    n/64 ≤ s * e := by
  have h : 1 - ((1-θ)^2)^2 ≤ 4*θ := by
    nlinarith [sq_nonneg θ, sq_nonneg ((1-θ)^2 - 1)]
  linarith [mul_le_mul_of_nonneg_right h hW]

#print axioms pairing
#print axioms crossed
#print axioms aggregate
#print axioms margin
#print axioms trade

end ConflictNoise
