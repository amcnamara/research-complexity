import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ShiftBlocks
open Finset

/-- Sum the upper recurrence on the expected forced fraction. -/
theorem upper (f : ℕ → ℝ) (n : ℕ) (err : ℝ)
    (h : ∀ i < n, f (i+1) + 7/5 * f i ≤ 1 + err)
    (left : f 0 ≤ 1) (right : 0 ≤ f n) :
    12/5 * ∑ i ∈ range n, f i ≤ (n : ℝ) * (1+err) + 1 := by
  have s := sum_le_sum (s := range n) (fun i hi => h i (mem_range.mp hi))
  rw [sum_const, card_range, nsmul_eq_mul, sum_add_distrib, ← mul_sum] at s
  have t := sum_range_succ' f n
  rw [sum_range_succ] at t
  linarith

/-- Trace a scalar from the rejection cutoff using only jumps of size
at most r, bounding the total by the ceiling charge without division. -/
theorem chain (f : ℕ → ℝ) (r : ℕ) (c : ℝ) (hr : 0 < r) (hc : 0 ≤ c)
    (step : ∀ m j : ℕ, j ≤ r → f (m+j) - f m ≤ c) (n : ℕ) :
    r * (f n - f 0) ≤ ((n : ℝ) + r) * c := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hnr : n ≤ r
    · have t := step 0 n hnr
      rw [zero_add] at t
      have hp : 0 ≤ (n : ℝ) := Nat.cast_nonneg n
      have hq : 0 ≤ (r : ℝ) := Nat.cast_nonneg r
      linarith [mul_le_mul_of_nonneg_left t hq, mul_nonneg hp hc]
    · have hle : r ≤ n := (lt_of_not_ge hnr).le
      have old := ih (n-r) (Nat.sub_lt (lt_of_lt_of_le hr hle) hr)
      rw [Nat.cast_sub hle] at old
      have near := step (n-r) r le_rfl
      rw [Nat.sub_add_cancel hle] at near
      linarith [mul_le_mul_of_nonneg_left near (Nat.cast_nonneg (α := ℝ) r)]

/-- Combine the scalar jump costs of the individual edge blocks. -/
theorem blocks {ι : Type} (s : Finset ι) (r c : ι → ℝ) (N g h : ℝ)
    (size : N ≤ ∑ i ∈ s, (r i)^2)
    (step : ∀ i ∈ s, r i * g ≤ c i * h)
    (pos : ∀ i ∈ s, 0 ≤ r i * g) :
    N * g^2 ≤ (∑ i ∈ s, (c i)^2) * h^2 := by
  refine (mul_le_mul_of_nonneg_right size (sq_nonneg g)).trans ?_
  rw [sum_mul, sum_mul]
  apply sum_le_sum
  intro i hi
  rw [← mul_pow, ← mul_pow, pow_two, pow_two]
  exact mul_self_le_mul_self (pos i hi) (step i hi)

theorem constants (d a : ℝ) (hd : d ≤ 5) (ha : 0 ≤ a) (small : a ≤ 5/24) :
    d*a^2 ≤ 125/576 ∧ 125/576 < (1:ℝ)/4 ∧ 2*d*a^2 < 1/2 := by
  have h : d*a^2 ≤ 125/576 := by
    linarith [mul_le_mul_of_nonneg_right hd (sq_nonneg a), mul_self_le_mul_self ha small]
  exact ⟨h, by norm_num, by linarith⟩

#print axioms upper
#print axioms chain
#print axioms blocks
#print axioms constants
end ShiftBlocks
