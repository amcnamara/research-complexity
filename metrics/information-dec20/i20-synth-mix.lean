import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

/-! A bounded test of the reverse second moment. The two expectation
estimates (typical-set deletion and a Gaussian limit) remain external. -/
namespace MixDual
open Finset

theorem dual {X J : Type} [Fintype X] [Fintype J]
    (P Q g : X → ℝ) (a : J → ℝ) (q : J → X → ℝ) (A B : ℝ)
    (ha : ∀ j, 0 ≤ a j) (mass : ∑ j, a j = 1)
    (mix : ∀ x, Q x = ∑ j, a j * q j x)
    (pos : ∀ x, 0 < Q x)
    (low : A ≤ ∑ x, P x * g x)
    (high : ∀ j, ∑ x, q j x * g x ^ 2 ≤ B) :
    2 * A - B ≤ ∑ x, P x ^ 2 / Q x := by
  have h : ∑ x, Q x * g x ^ 2 ≤ B := by
    simp only [mix, sum_mul, mul_assoc]
    rw [sum_comm]
    calc
      _ = ∑ j, a j * ∑ x, q j x * g x ^ 2 := by simp only [mul_sum]
      _ ≤ ∑ j, a j * B :=
        sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (high j) (ha j)
      _ = B := by rw [← sum_mul, mass, one_mul]
  calc
    _ ≤ 2 * (∑ x, P x * g x) - ∑ x, Q x * g x ^ 2 := by linarith
    _ = ∑ x, (2 * (P x * g x) - Q x * g x ^ 2) := by
      rw [mul_sum, sum_sub_distrib]
    _ ≤ _ := by
      refine sum_le_sum fun x _ => ?_
      rw [le_div_iff₀ (pos x)]
      nlinarith only [sq_nonneg (P x - Q x * g x)]

theorem cap (w : ℝ) (hw : 4 + 2 * Real.sqrt 3 < w) :
    2 < w / Real.sqrt (2*w-1) := by
  have h : 4 < w := by linarith [Real.sqrt_nonneg 3]
  have hs : 0 < 2*w-1 := by linarith
  have h1 : 4 - 2 * Real.sqrt 3 < w := by linarith [Real.sqrt_nonneg 3]
  have h2 : 4 * (2*w-1) < w^2 := by
    nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3),
      mul_pos (sub_pos.mpr hw) (sub_pos.mpr h1)]
  rw [lt_div_iff₀ (Real.sqrt_pos.mpr hs)]
  nlinarith [Real.sq_sqrt hs.le, Real.sqrt_nonneg (2*w-1)]

#print axioms dual
#print axioms cap
end MixDual
