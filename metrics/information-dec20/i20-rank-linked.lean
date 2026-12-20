import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Linked

open Finset

/-- Interpolation of an expected record polynomial in reciprocal sample
size. Written with the constant term separated from positive powers. -/
theorem interpolate {ι : Type*} [Fintype ι] (a x : ι → ℝ)
    (w : ∑ i, a i = 1) (r : ℕ)
    (h : ∀ k < r, ∑ i, a i * x i ^ (k+1) = 0) (c : ℕ → ℝ) (u : ℝ) :
    ∑ i, a i * (u + ∑ k ∈ range r, c k * x i ^ (k+1)) = u := by
  simp_rw [mul_add]
  rw [sum_add_distrib, ← sum_mul, w, one_mul]
  suffices (∑ i, a i * ∑ k ∈ range r, c k * x i ^ (k+1)) = 0 by
    rw [this, add_zero]
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro k hk
  simp_rw [mul_left_comm (a _) (c k), ← mul_sum]
  rw [h k (mem_range.mp hk), mul_zero]

/-- At an ancestor cut the spine can go into the selected branch,
contributing a shorter linked record, or the fixed branch, where
at most one earlier sibling makes a first-order contribution. -/
theorem crossing {ι κ : Type*} [Fintype ι] [Fintype κ]
    (w v : ι → ℝ) (u : ι → κ → ℝ) (a b : ℝ) (f : κ → ℝ)
    (empty : ∑ i, w i = 0) (record : ∑ i, w i * v i = 0)
    (single : ∀ j, ∑ i, w i * u i j = 0) :
    ∑ i, w i * (a * v i + b + ∑ j, f j * u i j) = 0 := by
  simp_rw [mul_add, sum_add_distrib, ← sum_mul, empty, zero_mul, add_zero]
  have main : ∑ i, w i * (a * v i) = 0 := by
    simp_rw [mul_left_comm (w _) a, ← mul_sum, record, mul_zero]
  rw [main, zero_add]
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro j _
  simp_rw [mul_left_comm (w _) (f j), ← mul_sum, single, mul_zero]

/-- An advantage from the retained target mass on the sign event
cannot be attributed to reweighting a fixed list. -/
theorem signGap (p q : ℝ) (hp : 7/8 ≤ p) (hq : q ≤ 3/4) :
    1/8 ≤ p-q := by linarith

#print axioms interpolate
#print axioms crossing
#print axioms signGap
end Linked
