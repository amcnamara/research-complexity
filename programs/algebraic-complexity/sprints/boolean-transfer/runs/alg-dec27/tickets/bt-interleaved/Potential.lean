import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Interleaved
open Finset

variable {Ω : Type*} [Fintype Ω]

/-- Unnormalised gain from outcomes above the pivot rank. -/
theorem gain_credit (R : Ω → ℕ) (r : ℕ) (d : ℚ) (hd : 0 ≤ d)
    (h1 : d ≤ 1 / 4) :
    (∑ i, d ^ R i) + (3 / 4 * d ^ r) *
      (∑ i, if r < R i then (1:ℚ) else 0) ≤
      ∑ i, d ^ min r (R i) := by
  rw [mul_sum, ← sum_add_distrib]
  refine sum_le_sum (fun i _ => ?_)
  have h : d ≤ 1 := by linarith
  by_cases hs : r < R i
  · rw [if_pos hs, min_eq_left hs.le, mul_one]
    have p := pow_le_pow_of_le_one hd h hs
    change d ^ R i ≤ d ^ (r+1) at p
    rw [pow_succ] at p
    linarith [mul_le_mul_of_nonneg_left h1 (pow_nonneg hd r)]
  · rw [if_neg hs, mul_zero, add_zero, min_eq_right (le_of_not_gt hs)]

/-- Compare the parent potential to the mean of two children.
The assumptions are a truncated exponential moment and, for two positive
small ranks, a lower count of outcomes gaining at least one rank.
No independence assumption on the child ranks or shared coefficients. -/
theorem two_children (R : Ω → ℕ) (a b u : ℕ) (hu : 1 ≤ u) (d : ℚ)
    (hd : 0 ≤ d) (h1 : d ≤ 1 / 4)
    (moment : 16 * (∑ i, d ^ min (min u (max a b)) (R i)) ≤
      17 * (Fintype.card Ω:ℚ) * d ^ min u (max a b))
    (gain : max a b < u → 0 < min a b →
      3 * (Fintype.card Ω:ℚ) ≤
        4 * ∑ i, if max a b < R i then (1:ℚ) else 0) :
    (1 - 2 * d ^ u) * (((1 - d^a) + (1 - d^b)) * (Fintype.card Ω:ℚ))
      ≤ 2 * ∑ i, (1 - d ^ R i) := by
  have h : d ≤ 1 := by linarith
  have hn := Nat.cast_nonneg (α := ℚ) (Fintype.card Ω)
  have ha : d^a ≤ 1 := pow_le_one₀ hd h
  have hb : d^b ≤ 1 := pow_le_one₀ hd h
  have basic : (∑ i, d ^ R i) ≤ ∑ i, d ^ min (min u (max a b)) (R i) :=
    sum_le_sum fun i _ => pow_le_pow_of_le_one hd h (min_le_right _ _)
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one]
  by_cases big : u ≤ max a b
  · rw [min_eq_left big] at moment basic
    have hu' := pow_le_pow_of_le_one hd h hu
    rw [pow_one] at hu'
    have cmp := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
      (show (1-d^a)+(1-d^b) ≤ 2 by linarith [pow_nonneg hd a, pow_nonneg hd b]) hn)
      (show 0 ≤ 1-2*d^u by linarith)
    linarith [mul_nonneg hn (pow_nonneg hd u)]
  have small : max a b < u := lt_of_not_ge big
  rw [min_eq_right small.le] at moment basic
  refine le_trans (mul_le_of_le_one_left
    (mul_nonneg (add_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)) hn)
    (by linarith [pow_nonneg hd u] : 1 - 2*d^u ≤ 1)) ?_
  by_cases pos : 0 < min a b
  · have credit := gain_credit R (max a b) d hd h1
    have strong := mul_le_mul_of_nonneg_left (gain small pos) (pow_nonneg hd (max a b))
    have hna := mul_le_mul_of_nonneg_right
      (pow_le_pow_of_le_one hd h (le_max_left a b)) hn
    have hnb := mul_le_mul_of_nonneg_right
      (pow_le_pow_of_le_one hd h (le_max_right a b)) hn
    linarith [mul_nonneg hn (pow_nonneg hd (max a b))]
  by_cases hz : max a b = 0
  · have az : a = 0 := by omega
    have bz : b = 0 := by omega
    have hsum : (∑ i, d ^ R i) ≤ (Fintype.card Ω:ℚ) := by
      simpa using (sum_le_sum (s := univ) (fun i _ => show d ^ R i ≤ 1 from
        pow_le_one₀ hd h))
    rw [az, bz, pow_zero]
    linarith
  have hmax : d ^ max a b ≤ 1/4 := by
    have hh := pow_le_pow_of_le_one hd h (show 1 ≤ max a b by omega)
    rw [pow_one] at hh
    exact hh.trans h1
  have low := mul_le_mul_of_nonneg_right hmax hn
  rcases show a = 0 ∨ b = 0 by omega with az | bz
  · rw [az, pow_zero]
    linarith [mul_nonneg hn (pow_nonneg hd b)]
  · rw [bz, pow_zero]
    linarith [mul_nonneg hn (pow_nonneg hd a)]

#print axioms two_children

end Interleaved
