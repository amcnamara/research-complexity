import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Numerical steps of the loss comparison on nested cubes. -/
namespace Deletions
open Finset

theorem distinct_loss (r : ℕ) {s : ℝ} (lo : 0 ≤ s) (hi : s ≤ 1)
    (small : r * s ≤ 1) : r * s / 2 ≤ 1 - (1 - s)^r := by
  have nn : 0 ≤ (1 - s)^r := pow_nonneg (by linarith) _
  have h : (1 + r*s) * (1 - s)^r ≤ 1 := by
    refine le_trans (mul_le_mul_of_nonneg_right (one_add_mul_le_pow (by linarith : -2 ≤ s) r) nn) ?_
    rw [← mul_pow]
    exact pow_le_one₀ (by nlinarith) (by nlinarith [sq_nonneg s])
  have y : 0 ≤ 1 - (1 - s)^r := sub_nonneg.mpr (pow_le_one₀ (by linarith) (by linarith))
  nlinarith [mul_le_mul_of_nonneg_right small y]

variable {ι : Type*}

/-- The unnormalized operator in (10) has squared norm at most four. -/
theorem chain (s : Finset ι) (w : ι → ι → ℝ) (x : ι → ℝ)
    (pos : ∀ j i, 0 ≤ w j i)
    (row : ∀ j, ∑ i ∈ s, w j i ≤ 2)
    (col : ∀ i, ∑ j ∈ s, w j i ≤ 2) :
    ∑ j ∈ s, (∑ i ∈ s, w j i * x i)^2 ≤ 4 * ∑ i ∈ s, (x i)^2 := by
  calc
    _ ≤ ∑ j ∈ s, 2 * ∑ i ∈ s, w j i * (x i)^2 := by
      apply sum_le_sum
      intro j _
      let a := ∑ i ∈ s, w j i * x i
      have h : ∑ i ∈ s, (4*a*(w j i*x i) - a^2*w j i) ≤
          ∑ i ∈ s, 4*(w j i*(x i)^2) := by
        apply sum_le_sum
        intro i _
        nlinarith [mul_nonneg (pos j i) (sq_nonneg (a-2*x i))]
      rw [sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at h
      change 4*a*a - a^2*(∑ i ∈ s, w j i) ≤ _ at h
      change a^2 ≤ _
      nlinarith [mul_le_mul_of_nonneg_left (row j) (sq_nonneg a)]
    _ ≤ _ := by
      rw [← mul_sum, sum_comm, show (4:ℝ) = 2*2 by norm_num, mul_assoc]
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      rw [mul_sum]
      apply sum_le_sum
      intro i _
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (col i) (sq_nonneg _)

theorem one_bit {b u : ℝ} (big : 7/16 ≤ b) :
    b^2*(1 - 32*u^2) ≤ (b + 2*u)*(b - 2*u) := by
  have h : 1/8 ≤ b^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg u)]

noncomputable def p (a b : ℕ) (u : ℝ) : ℝ :=
  (1/2+u)^a * (1/2-u)^b

/-- Interpolation between the positive and farther negative biases. -/
theorem three_bias (a b : ℕ) {u : ℝ} (lo : 0 ≤ u) (hi : u ≤ 1/16)
    (small : ((a+b:ℕ) : ℝ)* (32*u^2) ≤ 1/2) :
    (p a b (-u))^2 ≤ 2 * (p a b u * p a b (-3*u)) := by
  have f : (1/2-u)^2*(1-32*u^2) ≤ (1/2+u)*(1/2+ -3*u) := by
    linarith [one_bit (u := u) (b := 1/2-u) (by linarith)]
  have g : (1/2+u)^2*(1-32*u^2) ≤ (1/2-u)*(1/2- -3*u) := by
    linarith [one_bit (u := u) (b := 1/2+u) (by linarith)]
  have nn : 0 ≤ 1 - 32*u^2 := by nlinarith
  have bound : (1:ℝ)/2 ≤ (1-32*u^2)^(a+b) := by
    rw [sub_eq_add_neg]
    refine le_trans ?_ (one_add_mul_le_pow (a := - (32*u^2)) (by linarith) (a+b))
    linarith
  have m := mul_le_mul (pow_le_pow_left₀ (by positivity) f a)
    (pow_le_pow_left₀ (by positivity) g b) (by positivity)
    (pow_nonneg (mul_nonneg (by linarith) (by linarith)) _)
  have eq : (p a b (-u))^2 * (1-32*u^2)^(a+b) ≤ p a b u * p a b (-3*u) := by
    unfold p
    rw [sub_neg_eq_add, ← sub_eq_add_neg (1/2 : ℝ) u, pow_add, mul_pow]
    simp only [mul_pow, ← pow_mul, Nat.mul_comm 2] at m
    simp only [← pow_mul]
    convert m using 1 <;> ring
  linarith [mul_le_mul_of_nonneg_left bound (sq_nonneg (p a b (-u)))]

#print axioms distinct_loss
#print axioms chain
#print axioms three_bias
end Deletions
