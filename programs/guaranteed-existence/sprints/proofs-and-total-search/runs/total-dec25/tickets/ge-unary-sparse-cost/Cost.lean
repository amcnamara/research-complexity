import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace RoutedCost
open Finset

theorem telescope (C : ℕ → ℤ) (n : ℕ) (zero : C 0 = n+1) (m : ℕ) :
    (∑ i ∈ range m, 2^i*(C i+n-2*C (i+1))) + 2^m*(C m-n) = 1 := by
  induction m with
  | zero => simp [zero]
  | succ m ih =>
    rw [sum_range_succ, pow_succ]
    linear_combination ih

-- x and y are the second moments of the two groups of links, z their joint value.
theorem alternating (x y z a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hx : x ≤ a^2) (hy : y ≤ b^2)
    (psd : ∀ s t : ℝ, 0 ≤ s^2*x + 2*s*t*z + t^2*y) :
    |z| ≤ a*b := by
  have p := mul_le_mul_of_nonneg_left hx (sq_nonneg b)
  have q := mul_le_mul_of_nonneg_left hy (sq_nonneg a)
  rw [abs_le]
  constructor
  · apply le_of_mul_le_mul_left _ (show 0 < 2*a*b by positivity)
    nlinarith [psd b a]
  · apply le_of_mul_le_mul_left _ (show 0 < 2*a*b by positivity)
    nlinarith [psd b (-a)]

-- Cells expanded into signed characters, including the zeroed characters.
theorem average {J : Type*} (s : Finset J) (f : J → ℝ) (cap : ℝ) (k : ℕ)
    (size : s.card = 2^k) (bound : ∀ j ∈ s, |f j| ≤ cap) :
    |∑ j ∈ s, f j| ≤ (2:ℝ)^k * cap := by
  refine (abs_sum_le_sum_abs _ s).trans ?_
  calc
    _ ≤ ∑ _j ∈ s, cap := sum_le_sum bound
    _ = _ := by simp [size]

-- r is sqrt(2), dividing by 2^k pays for all full parity words.
theorem lifted (r v : ℝ) (k q : ℕ) (hr : 1 ≤ r) (hs : r^2 = 2)
    (low : k ≤ q → |v| * r^q ≤ 1)
    (high : q < k → |v| ≤ r^q) :
    |v| * r^q ≤ (2:ℝ)^k := by
  by_cases h : k ≤ q
  · exact (low h).trans (one_le_pow₀ (by norm_num))
  have hp := lt_of_not_ge h
  have r0 : 0 ≤ r := by linarith
  calc
    _ ≤ r^q*r^q := mul_le_mul_of_nonneg_right (high hp) (pow_nonneg r0 _)
    _ = (2:ℝ)^q := by rw [← mul_pow, ← sq, hs]
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) hp.le

theorem mass {J : Type*} (s : Finset J) (a w : J → ℝ) (p : ℝ) (hn : 0 ≤ p)
    (identity : ∑ j ∈ s, a j*w j = 1)
    (peak : ∀ j ∈ s, |w j| * p ≤ 1) :
    p ≤ ∑ j ∈ s, |a j| := by
  calc
    p = ∑ j ∈ s, a j*w j*p := by rw [← sum_mul, identity, one_mul]
    _ ≤ ∑ j ∈ s, |a j| := by
      apply sum_le_sum
      intro j hj
      rw [mul_assoc]
      exact (le_abs_self _).trans (by
        rw [abs_mul, abs_mul, abs_of_nonneg hn]
        exact mul_le_of_le_one_right (abs_nonneg _) (peak j hj))

#print axioms telescope
#print axioms alternating
#print axioms average
#print axioms lifted
#print axioms mass
end RoutedCost
