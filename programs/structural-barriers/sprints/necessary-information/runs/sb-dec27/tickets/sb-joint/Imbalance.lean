import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! (3) of imbalance.md after clearing denominators, and the two
inequalities for the expected cost of one common price function. -/
namespace JointProjection
open Finset

theorem six {x : ℤ} (h : x < 13) :
    x ≤ 12 ∧ 26*7 - 15*x ≥ 2*(13-x) := by omega

theorem eight {x : ℤ} (h : x < 12) :
    x ≤ 11 ∧ 24*7 - 15*x ≥ 3*(12-x) := by omega

theorem seven {x a : ℤ} (h : x+2*a < 19) (size : 15 ≤ x+a) :
    12 ≤ x ∧ 25*(7-a) - 8*x ≥ 4*(19-x-2*a) ∧ 3*(7-a) ≥ x := by omega

theorem nine {x a : ℤ} (h : x+a < 16) (size : 15 ≤ x+a) (outside : 11 ≤ x) :
    23*(7-a) - 6*x ≥ 3*(16-x-a) ∧ 11*(7-a) ≥ 3*x := by omega

theorem average {I J : Type} [Fintype I] [Fintype J]
    (row : I → J → ℚ) (mass f : I → ℚ) (price : J → ℚ)
    (D b u d : ℚ)
    (price_nn : ∀ j, 0 ≤ price j) (mass_nn : ∀ i, 0 ≤ mass i)
    (one : ∑ i, mass i = 1) (pd : 0 ≤ d)
    (cost : ∀ i, d*(D-f i) ≤ ∑ j, row i j * price j)
    (cheap : ∑ i, mass i * f i ≤ b*u)
    (cap : ∀ j, ∑ i, mass i * row i j ≤ u) :
    d*(D-b*u) ≤ u * ∑ j, price j := by
  calc
    d*(D-b*u) ≤ d*(D - ∑ i, mass i * f i) := by
      apply mul_le_mul_of_nonneg_left _ pd
      linarith
    _ = ∑ i, mass i * (d*(D-f i)) := by
      have eqn : ∑ i, mass i * (d*(D-f i)) =
          d * ∑ i, mass i * (D-f i) := by
        rw [mul_sum]
        exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
      rw [eqn]
      simp only [mul_sub, sum_sub_distrib, ← sum_mul, one, one_mul]
    _ ≤ ∑ i, mass i * ∑ j, row i j * price j :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cost i) (mass_nn i)
    _ = ∑ j, (∑ i, mass i * row i j) * price j := by
      simp only [mul_sum, sum_mul, mul_assoc]
      exact sum_comm
    _ ≤ ∑ j, u*price j :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (cap j) (price_nn j)
    _ = u * ∑ j, price j := (mul_sum _ _ _).symm

#print axioms six
#print axioms eight
#print axioms seven
#print axioms nine
#print axioms average
end JointProjection
