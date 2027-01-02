import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixThreshold
open Finset

/-- Sum all determinant ratios from replacing one row. Here L is
the new leverage and d the dimension of the residual. -/
theorem swap {I : Type*} (s : Finset I) (p v : I → ℝ) (d L : ℝ)
    (trace : ∑ i ∈ s, p i = d) (norm : ∑ i ∈ s, v i^2 = L)
    (each : ∀ i ∈ s, (1-p i)*(1+L)+v i^2 ≤ 1) :
    ((s.card : ℝ)-d+1)*L ≤ d := by
  have h := sum_le_sum each
  rw [sum_add_distrib, ← sum_mul, sum_sub_distrib, trace, norm,
    sum_const, nsmul_eq_mul, mul_one] at h
  linarith

/-- l1 squared controlled by the length times squared l2. -/
theorem budget {I : Type*} (s : Finset I) (v : I → ℝ) :
    (∑ i ∈ s, |v i|)^2 ≤ (s.card : ℝ)*∑ i ∈ s, v i^2 := by
  have base : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, (v i^2 - (2*|v i|)*|v j| + v j^2) := by
    refine sum_nonneg fun i _ => sum_nonneg fun j _ => ?_
    nlinarith [sq_nonneg (|v i|-|v j|), sq_abs (v i), sq_abs (v j)]
  simp_rw [sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul,
           ← mul_sum, ← sum_mul, ← mul_sum] at base
  linarith

/-- The endpoint leaves a strict reserve even when the error attains
the allowed bound and the residual has full permitted rank. -/
theorem strict (h L w : ℝ) (hh : 1 ≤ h)
    (bound : (h^2-h+1)*L ≤ h) (cost : w^2 ≤ h^2*L) :
    w^2 < h+1 := by
  have hd : 0 < h^2-h+1 := by nlinarith
  apply lt_of_mul_lt_mul_left _ hd.le
  have h₁ := mul_le_mul_of_nonneg_left bound (sq_nonneg h)
  have h₂ := mul_le_mul_of_nonneg_left cost hd.le
  linarith

/-- Nonnegative row budget and two signed parts realize the correction. -/
theorem split (x y η : ℝ) (a : -η ≤ y) (b : y ≤ η) :
    0 ≤ (|x|+x)/2 ∧ 0 ≤ (|x|-x)/2 ∧ 0 ≤ η-y ∧ 0 ≤ η+y ∧
      ((|x|+x)/2)*(η-y)+((|x|-x)/2)*(η+y) = |x| * η-x*y := by
  have h := le_abs_self x
  have h' := neg_le_abs x
  exact ⟨by linarith, by linarith, by linarith, by linarith, by ring⟩

/-- A running parity transition pays one final disagreement per part. -/
theorem localPay (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ b+a-(a+b-2*a*b) := by nlinarith [mul_nonneg ha hb]

#print axioms swap
#print axioms budget
#print axioms strict
#print axioms split
#print axioms localPay
end SuffixThreshold
