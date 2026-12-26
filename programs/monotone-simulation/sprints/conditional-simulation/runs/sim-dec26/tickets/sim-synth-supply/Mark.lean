import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Supply
open Finset

/-- A common empirical approximation makes its minimizing challenge
    a genuine near-minimizer at each representative. -/
theorem response {Z I : Type} (s : Finset Z) (w : Z → ℝ)
    (trueScore sampled : Z → I → ℝ) (opt pick : Z → I) (e : ℝ)
    (pos : ∀ z ∈ s, 0 ≤ w z) (norm : ∑ z ∈ s, w z = 1)
    (close : ∀ z ∈ s, ∀ i, |sampled z i - trueScore z i| ≤ e)
    (least : ∀ z ∈ s, ∀ i, sampled z (pick z) ≤ sampled z i) :
    ∑ z ∈ s, w z * trueScore z (pick z) ≤
      (∑ z ∈ s, w z * trueScore z (opt z)) + 2*e := by
  calc
    _ ≤ ∑ z ∈ s, w z * (trueScore z (opt z) + 2*e) := by
      apply sum_le_sum
      intro z hz
      apply mul_le_mul_of_nonneg_left _ (pos z hz)
      linarith [(abs_le.mp (close z hz (pick z))).1,
        (abs_le.mp (close z hz (opt z))).2, least z hz (opt z)]
    _ = _ := by simp only [mul_add, sum_add_distrib, ← sum_mul, norm, one_mul]

/-- The mass of a collision class of size d in a weighted moment. -/
theorem collision {Z : Type} (s : Finset Z) (w : Z → ℝ)
    (m : ℝ) (pos : ∀ z ∈ s, 0 ≤ w z)
    (norm : ∑ z ∈ s, w z = 1) (cap : ∀ z ∈ s, w z ≤ m)
    (d : ℕ) : ∑ z ∈ s, (w z)^(d+1) ≤ m^d := by
  calc
    _ ≤ ∑ z ∈ s, m^d * w z := by
      apply sum_le_sum
      intro z hz
      rw [pow_succ]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (pos z hz) (cap z hz) d) (pos z hz)
    _ = _ := by rw [← mul_sum, norm, mul_one]

/-- A partition without singleton blocks leaves at least half the
    exponent in powers of the maximum orbit mass. -/
theorem exponent {B : Type} (blocks : Finset B) (d : B → ℕ)
    (j : ℕ) (total : ∑ b ∈ blocks, (d b + 1) = 2*j)
    (none : ∀ b ∈ blocks, 1 ≤ d b) :
    j ≤ ∑ b ∈ blocks, d b := by
  have h : (∑ b ∈ blocks, (d b + 1)) ≤ ∑ b ∈ blocks, (d b + d b) :=
    sum_le_sum fun b hb => Nat.add_le_add_left (none b hb) (d b)
  rw [sum_add_distrib (f := d) (g := d)] at h
  omega

/-- Recover one good population from an average of pointwise minima. -/
theorem population {Z : Type} (s : Finset Z) (w score : Z → ℝ)
    (cut : ℝ) (pos : ∀ z ∈ s, 0 ≤ w z)
    (norm : ∑ z ∈ s, w z = 1)
    (cap : ∀ z ∈ s, score z ≤ 1) (lo : 0 ≤ cut)
    (avg : 2*cut ≤ ∑ z ∈ s, w z * score z) :
    cut ≤ ∑ z ∈ s with cut ≤ score z, w z := by
  have h : (∑ z ∈ s, w z * score z) ≤
      ∑ z ∈ s, (w z * cut + if cut ≤ score z then w z else 0) := by
    apply sum_le_sum
    intro z hz
    split_ifs with h
    · have u := mul_le_mul_of_nonneg_left (cap z hz) (pos z hz)
      linarith [mul_nonneg (pos z hz) lo]
    · rw [add_zero]
      exact mul_le_mul_of_nonneg_left (le_of_not_ge h) (pos z hz)
  rw [sum_add_distrib, ← sum_mul, norm, one_mul, ← sum_filter] at h
  linarith

#print axioms response
#print axioms collision
#print axioms exponent
#print axioms population
end Supply
