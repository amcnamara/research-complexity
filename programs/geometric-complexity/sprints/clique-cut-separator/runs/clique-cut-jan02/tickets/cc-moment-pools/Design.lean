import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Exclusions
open Finset

-- The three coefficients of the uniform Gram matrix, read on two edges
-- sharing zero, one and two endpoints.
theorem pairGram (p₂ p₃ p₄ : ℝ) :
    p₄ + (p₃-p₄) = p₃ ∧ p₄ + 2*(p₃-p₄) + (p₂-2*p₃+p₄) = p₂ := by
  constructor <;> ring

-- Every incidence feature contributes a positive semidefinite matrix.
theorem outer (I : Finset ℕ) (x a : ℕ → ℝ) :
    0 ≤ ∑ i ∈ I, ∑ j ∈ I, x i * a i * (x j * a j) := by
  simp_rw [← mul_sum]
  rw [← sum_mul]
  exact mul_self_nonneg _

-- An entrywise perturbation, tested against an arbitrary coefficient vector.
theorem perturbation (I : Finset ℕ) (x : ℕ → ℝ) (A : ℕ → ℕ → ℝ) (e : ℝ)
    (ha : ∀ i ∈ I, ∀ j ∈ I, |A i j| ≤ e) :
    |∑ i ∈ I, ∑ j ∈ I, x i * A i j * x j| ≤ e*(∑ i ∈ I, |x i|)^2 := by
  have h : (∑ i ∈ I, ∑ j ∈ I, e * |x i| * |x j|) = e*(∑ i ∈ I, |x i|)^2 := by
    simp_rw [← mul_sum]
    rw [← sum_mul, ← mul_sum, sq, mul_assoc]
  rw [← h]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
  rw [abs_mul, abs_mul, mul_comm |x i|]
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (ha i hi j hj) (abs_nonneg _)) (abs_nonneg _)

-- t is the ground size times the norm of the correction vector, v the ground size.
theorem correction (t v e : ℝ) (ht : 0 ≤ t)
    (bound : t^2 ≤ 4*v^6*e*t) (small : 64*v^6*e ≤ 1) :
    t ≤ 1/16 := by
  by_contra! h
  nlinarith only [h, bound, mul_le_mul_of_nonneg_right small ht]

-- Reweighting is exact for every individual pair coordinate.
theorem exact (I J : Finset ℕ) (w f a : ℕ → ℝ) (x : ℕ → ℕ → ℝ) (target : ℝ)
    (h : ∑ j ∈ J, a j * (∑ i ∈ I, w i * f i * x i j) =
        target - ∑ i ∈ I, w i * f i) :
    ∑ i ∈ I, w i * (1 + ∑ j ∈ J, a j*x i j) * f i = target := by
  have p (i : ℕ) :
      w i * (1 + ∑ j ∈ J, a j * x i j) * f i =
      w i * f i + ∑ j ∈ J, a j * (w i * f i * x i j) := by
    rw [mul_add, add_mul, mul_one, mul_sum, sum_mul]
    congr 1
    exact sum_congr rfl fun j _ => by ring
  simp_rw [p]
  rw [sum_add_distrib, sum_comm (s := I) (t := J)]
  simp_rw [← mul_sum]
  linarith only [h]

-- At a given outside mask, the high part is distorted by factors in [1/2,3/2].
theorem retained (u x a m b : ℝ) (hb : 0 ≤ b)
    (old : m ≤ b*a) (lower : a ≤ 2*x) (upper : 2*u ≤ 3*m) :
    u ≤ (3*b)*x := by
  linarith only [old, upper, mul_le_mul_of_nonneg_left lower hb]

#print axioms pairGram
#print axioms outer
#print axioms perturbation
#print axioms correction
#print axioms exact
#print axioms retained
end Exclusions
