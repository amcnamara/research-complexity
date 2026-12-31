import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Finsupp.LinearCombination
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RegisterRestriction
open Finset

/-- Isolating one displacement in each of two copies. The equations for the
control directions are taken after quotienting out the common correction.
Only the sum of the two old linear pieces needs full mixed rank. -/
theorem isolate {V W : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]
    (X A B : V →ₗ[ℝ] W) (u v x : V) (c e : W)
    (mixed : X x = A x + B x)
    (left : X u = A (u+x) + B u + c)
    (right : X v = A v + B (v+x) + e)
    (small : X (u+v) = A (u+v) + B (u+v)) :
    X x + (c+e) = 0 := by
  simp only [map_add] at left right small
  rw [left, right] at small
  rw [mixed]
  calc
    _ = (A u + A x + B u + c + (A v + (B v + B x) + e)) -
        (A u + A v + (B u + B v)) := by abel
    _ = 0 := sub_eq_zero.mpr small

/-- Sparse columns on the fixed refinement set have unit total capacity
at each physical gate. Dense tests there can have very little weight. -/
theorem commonCost {I J : Type*} (S : Finset I) (T : Finset J)
    (b : J → I → ℝ) (w : J → ℝ) (D : ℝ)
    (cost : ∀ j ∈ T, D ≤ ∑ i ∈ S, b j i)
    (capacity : ∀ i ∈ S, (∑ j ∈ T, w j * b j i) ≤ 1)
    (nn : ∀ j ∈ T, 0 ≤ w j) :
    (∑ j ∈ T, w j) * D ≤ (S.card : ℝ) := by
  calc
    _ = ∑ j ∈ T, w j * D := sum_mul _ _ _
    _ ≤ ∑ j ∈ T, w j * ∑ i ∈ S, b j i :=
      sum_le_sum fun j h => mul_le_mul_of_nonneg_left (cost j h) (nn j h)
    _ = ∑ i ∈ S, ∑ j ∈ T, w j * b j i := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ _i ∈ S, (1 : ℝ) := sum_le_sum capacity
    _ = _ := by simp

/-- Bad directions have at least twice the mean-square baseline. The
global upper bound counts all equal pairs and at most one collision for
each ordered distinct pair. -/
theorem badCount {I : Type*} (S B : Finset I) (c : I → ℝ) (q n : ℝ)
    (sub : B ⊆ S) (card : (S.card : ℝ) = q) (hq : 0 ≤ q) (hn : 0 < n)
    (pairs : (∑ i ∈ S, c i) ≤ q*n + n^2)
    (base : ∀ i ∈ S, n^2 ≤ q * c i)
    (small : ∀ i ∈ B, 2*n^2 ≤ q * c i) :
    (B.card : ℝ) * n ≤ q^2 := by
  have lo : (B.card : ℝ) * n^2 ≤ ∑ i ∈ S, (q*c i - n^2) := by
    calc
      _ = ∑ _i ∈ B, n^2 := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ i ∈ B, (q*c i - n^2) := sum_le_sum fun i h => by linarith [small i h]
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg sub fun i h _ => sub_nonneg.mpr (base i h)
  rw [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul, card] at lo
  have ub := mul_le_mul_of_nonneg_left pairs hq
  apply le_of_mul_le_mul_right _ hn
  linarith

#print axioms isolate
#print axioms commonCost
#print axioms badCount
end RegisterRestriction
