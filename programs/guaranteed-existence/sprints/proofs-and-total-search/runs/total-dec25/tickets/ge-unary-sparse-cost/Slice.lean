import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RoutingSlice
open Finset

-- a is the expansion of a masked test in a fixed space of dimension I.card.
-- b consists of coordinates of the permuted high-degree vector in that space.
theorem maskedAverage {P J : Type*} (Ω : Finset P) (I : Finset J)
    (a b : P → J → ℝ) (cap : ℝ)
    (unit : ∀ p ∈ Ω, ∑ j ∈ I, a p j ^ 2 ≤ 1)
    (orbit : ∀ j ∈ I, ∑ p ∈ Ω, b p j ^ 2 ≤ Ω.card * cap) :
    (∑ p ∈ Ω, ∑ j ∈ I, a p j * b p j) ^ 2 ≤
      (Ω.card : ℝ)^2 * I.card * cap := by
  have bound : ∀ p ∈ Ω, (∑ j ∈ I, a p j * b p j) ^ 2 ≤ ∑ j ∈ I, b p j ^ 2 := by
    intro p hp
    have hp' : 0 ≤ ∑ j ∈ I, b p j ^ 2 :=
      sum_nonneg (fun j _ => sq_nonneg _)
    exact (sum_mul_sq_le_sq_mul_sq I (a p) (b p)).trans
      (mul_le_of_le_one_left hp' (unit p hp))
  have mean := sum_mul_sq_le_sq_mul_sq Ω (fun _ => (1:ℝ))
    (fun p => ∑ j ∈ I, a p j * b p j)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at mean
  refine mean.trans ?_
  calc
    _ ≤ Ω.card * ∑ p ∈ Ω, ∑ j ∈ I, b p j ^ 2 :=
      mul_le_mul_of_nonneg_left (sum_le_sum bound) (Nat.cast_nonneg _)
    _ = Ω.card * ∑ j ∈ I, ∑ p ∈ Ω, b p j ^ 2 := by rw [sum_comm]
    _ ≤ Ω.card * ∑ _j ∈ I, Ω.card * cap :=
      mul_le_mul_of_nonneg_left (sum_le_sum orbit) (Nat.cast_nonneg _)
    _ = _ := by simp only [sum_const, nsmul_eq_mul]; ring

-- Orthogonal decomposition of the orbit covariance into components.
theorem spectralCap {J : Type*} (I : Finset J) (v u invDim : J → ℝ) (cap : ℝ)
    (hv : ∀ j ∈ I, 0 ≤ v j) (hu : ∀ j ∈ I, 0 ≤ u j)
    (hu1 : ∑ j ∈ I, u j ≤ 1) (hv1 : ∑ j ∈ I, v j ≤ 1)
    (hc : 0 ≤ cap) (hd : ∀ j ∈ I, invDim j ≤ cap) :
    ∑ j ∈ I, v j * u j * invDim j ≤ cap := by
  have step : ∀ j ∈ I, v j * u j * invDim j ≤ v j * cap := by
    intro j hj
    have h1 := (single_le_sum hu hj).trans hu1
    exact (mul_le_mul_of_nonneg_left (hd j hj) (mul_nonneg (hv j hj) (hu j hj))).trans
      (mul_le_mul_of_nonneg_right (mul_le_of_le_one_right (hv j hj) h1) hc)
  refine (sum_le_sum step).trans ?_
  rw [← sum_mul]
  exact mul_le_of_le_one_left hc hv1

#print axioms maskedAverage
#print axioms spectralCap
end RoutingSlice
