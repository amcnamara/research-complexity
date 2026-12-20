import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RoleCovariance
open Finset

/-- The diagonal cushion pays for a separate signed correction on every
role pair, including the symmetric correction on each diagonal. -/
theorem cushion {I : Type*} [Fintype I] (a : I → ℝ) (c : I → I → ℝ)
    (d : ℝ) (hd : 0 ≤ d)
    (hc : ∀ i j, |c i j| ≤ d*a i*a j) :
    |∑ i, ∑ j, c i j| ≤ d * (Fintype.card I : ℝ) * ∑ i, a i ^ 2 := by
  calc
    _ ≤ ∑ i, ∑ j, d*a i*a j := by
      apply (abs_sum_le_sum_abs _ _).trans
      refine sum_le_sum fun i _ => ?_
      exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => hc i j)
    _ = d * (∑ i, a i)^2 := by
      simp_rw [← mul_sum, ← sum_mul, ← mul_sum]
      ring
    _ ≤ _ := by
      have h := sum_mul_sq_le_sq_mul_sq univ (fun _ : I => (1:ℝ)) a
      simp at h
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left h hd

/-- Bound the angle error by the chord estimates after orthogonal replacement. -/
theorem transplant (s a b : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 1)
    (ha : a^2 ≤ 2*s^2) (hb : b^2 ≤ 2*(s^2)^2) : a+b ≤ 4*s := by
  have h1 : a ≤ 2*s := by nlinarith
  have h2 : b ≤ 2*s^2 := by nlinarith [sq_nonneg (s^2)]
  nlinarith

#print axioms cushion
#print axioms transplant
end RoleCovariance
