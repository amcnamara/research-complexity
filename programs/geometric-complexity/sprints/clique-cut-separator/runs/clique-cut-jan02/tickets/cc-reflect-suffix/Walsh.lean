import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixWalsh
open Finset

/-- Orthogonal sign rows collapse the sum of the expanded traces. -/
theorem traces {I J : Type*} [DecidableEq I] (s : Finset I) (t : Finset J)
    (w : I → J → ℝ) (p : I → I → ℝ) (m : ℝ)
    (orth : ∀ i ∈ s, ∀ j ∈ s, ∑ z ∈ t, w i z*w j z = if i = j then m else 0) :
    (∑ z ∈ t, ∑ i ∈ s, ∑ j ∈ s, (w i z*w j z)*(p i j)^2)
      = m * ∑ i ∈ s, (p i i)^2 := by
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [sum_comm]
  simp_rw [← sum_mul]
  rw [sum_eq_single_of_mem i hi]
  · rw [orth i hi i hi, if_pos rfl]
  · intro j hj h
    rw [orth i hi j hj, if_neg (Ne.symm h), zero_mul]

/-- A matrix fixing a unit vector has squared Frobenius norm at least one.
Negate the matrix first for a negative eigenvalue. -/
theorem unit {I : Type*} (s : Finset I) (q : I → I → ℝ) (v : I → ℝ)
    (norm : ∑ i ∈ s, v i^2 = 1)
    (fixes : ∀ i ∈ s, ∑ j ∈ s, q i j*v j = v i) :
    1 ≤ ∑ i ∈ s, ∑ j ∈ s, q i j^2 := by
  conv_lhs => rw [← norm]
  apply sum_le_sum
  intro i hi
  have aux : 0 ≤ ∑ j ∈ s, (q i j^2 - (2*v i)*(q i j*v j)+v i^2*v j^2) := by
    refine sum_nonneg fun j _ => ?_
    nlinarith [sq_nonneg (q i j-v i*v j)]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, fixes i hi, norm] at aux
  linarith

/-- Sum of supports on the dense restriction. W = density times dimension,
S = sum of squared row counts and L = number of live columns. -/
theorem density (m W S L r d : ℝ) (hd : 0 < d) (hr : 0 < r) (hS : 0 < S)
    (hw : W = r*d) (live : S ≤ L*W) (cap : L*r^2 ≤ m*S) : r ≤ m*d := by
  have cmp := calc
    S*r ≤ L*W*r := mul_le_mul_of_nonneg_right live hr.le
    _ = L*r^2*d := by rw [hw]; ring
    _ ≤ m*S*d := mul_le_mul_of_nonneg_right cap hd.le
    _ = S*(m*d) := by ring
  exact le_of_mul_le_mul_left cmp hS

/-- Two signed half parities. -/
theorem halves (a b c d : ℝ) (ha : a^2 = 1)
    (opp : a*b = -(c*d)) (hd : d^2 = 1) :
    (1-a*c)/2 + (1-b*d)/2 = 1 := by
  have h : b*d = -(a*c) := by
    calc
      b*d = a*d*(a*b) := by rw [show a*d*(a*b)=a^2*(b*d) by ring, ha, one_mul]
      _ = -(a*c) := by rw [opp, show a*d* -(c*d) = -(a*c)*d^2 by ring, hd, mul_one]
  rw [h]
  ring

#print axioms traces
#print axioms unit
#print axioms density
#print axioms halves
end SuffixWalsh
