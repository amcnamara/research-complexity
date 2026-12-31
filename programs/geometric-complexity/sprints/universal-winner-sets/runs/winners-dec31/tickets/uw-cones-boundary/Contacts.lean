import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace CrossingContacts

variable {I J : Type}

/-- Averaging cannot remove every positive term even if arbitrary
negative terms are allowed on the disjoint layer. -/
theorem witness (S : Finset J) (w : J → ℝ) (τ : ℝ)
    (h : ∑ j ∈ S, w j = 1) (small : (#S : ℝ)*τ < 1) :
    ∃ j ∈ S, τ < w j := by
  by_contra! no
  have upper := sum_le_sum no
  rw [sum_const, nsmul_eq_mul] at upper
  linarith

/-- The cover can miss some disjoint pairs and its component events
may have false positives on the singleton layer. -/
theorem errors (U : Finset I) (S : Finset J) (p : I → ℝ) (r : J → I → ℝ)
    (hit : I → ℝ) (bad : J → ℝ) (c η : ℝ)
    (hc : 0 ≤ c) (hp : ∀ i ∈ U, 0 ≤ p i)
    (cover : ∀ i ∈ U, hit i ≤ ∑ j ∈ S, r j i)
    (bound : ∀ j ∈ S, c * (∑ i ∈ U, p i * r j i) - bad j ≤ η) :
    c * (∑ i ∈ U, p i * hit i) ≤ (∑ j ∈ S, bad j) + (#S : ℝ)*η := by
  have h := sum_le_sum bound
  rw [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul, sum_comm] at h
  have e : (∑ i ∈ U, p i * hit i) ≤ ∑ i ∈ U, ∑ j ∈ S, p i * r j i := by
    apply sum_le_sum
    intro i hi
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (cover i hi) (hp i hi)
  linarith [mul_le_mul_of_nonneg_left e hc]

theorem both_signs (gap pairChange : ℝ)
    (h : |pairChange| < gap) :
    0 < gap + pairChange ∧ 0 < gap - pairChange := by
  have t := abs_lt.mp h
  constructor <;> linarith

theorem opposite (a m b : ℝ) (h : a * m = 1) :
    a * (m * b) = b ∧ (-a) * (m * b) = -b := by
  rw [← mul_assoc, ← mul_assoc, neg_mul, h, one_mul, neg_one_mul]
  simp

#print axioms witness
#print axioms errors
#print axioms both_signs
#print axioms opposite
end CrossingContacts
