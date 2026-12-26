import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace DigitCosts
open Finset

-- A varying function congruent to one has a gap at least the modulus.
theorem gap (m a b : ℤ) (hm : 0 < m) (h : 1+m*a ≠ 1+m*b) :
    m ≤ |(1+m*a) - (1+m*b)| := by
  have hab : a ≠ b := by intro e; apply h; rw [e]
  have h1 : 1 ≤ |a-b| := by
    rcases lt_or_gt_of_ne hab with hlt | hgt
    · linarith [neg_le_abs (a-b)]
    · linarith [le_abs_self (a-b)]
  rw [show 1+m*a - (1+m*b) = m*(a-b) by ring, abs_mul, abs_of_pos hm]
  exact le_mul_of_one_le_right hm.le h1

-- In normalized scale d = W(x) - W(x') and r = centered coefficient / modulus.
theorem localCharge {J : Type*} (s : Finset J) (r d : J → ℝ)
    (flip : ∀ j ∈ s, |d j| ≤ 1)
    (different : 1 ≤ |∑ j ∈ s, r j * d j|) : 1 ≤ ∑ j ∈ s, |r j| := by
  refine (different.trans (abs_sum_le_sum_abs _ s)).trans (sum_le_sum (fun j hj => ?_))
  rw [abs_mul]
  exact mul_le_of_le_one_right (abs_nonneg _) (flip j hj)

-- Unit and bit-length charges of one signed digit, through every finite horizon.
theorem unitPrice (h : ℕ) :
    (∑ i ∈ range h, (1:ℝ)/2^(i+1)) + 1/2^h = 1 := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [sum_range_succ, add_assoc]
    refine Eq.trans ?_ ih
    congr 1
    rw [pow_succ]
    field_simp
    ring

theorem bitPrice (p : ℝ) (h : ℕ) :
    (∑ i ∈ range h, (p+i+1)/2^(i+1)) + (p+h+2)/2^h = p+2 := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [sum_range_succ, add_assoc]
    refine Eq.trans ?_ ih
    congr 1
    rw [Nat.cast_succ, pow_succ]
    field_simp
    ring

-- i here starts at zero, corresponding to modulus 2^(i+1).
theorem triangular (h : ℕ) :
    (∑ i ∈ range h, ((h:ℝ)-i)) = h*((h:ℝ)+1)/2 ∧
    (∑ i ∈ range h, ((i:ℝ)+1)*(h-i)) = h*((h:ℝ)+1)*(h+2)/6 := by
  have lin : ∀ k : ℕ, (∑ i ∈ range k, ((i:ℝ)+1)) = k*((k:ℝ)+1)/2 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [sum_range_succ, ih, Nat.cast_succ]; ring
  induction h with
  | zero => simp
  | succ h ih =>
    rw [sum_range_succ, sum_range_succ, Nat.cast_succ]
    constructor
    · simp_rw [show ∀ i : ℕ, (h:ℝ)+1-i = (h-i)+1 from fun _ => by ring,
        sum_add_distrib, ih.1, sum_const, card_range, nsmul_eq_mul]
      ring
    · have hsum : (∑ i ∈ range h, ((i:ℝ)+1)*((h:ℝ)+1-i)) =
          (∑ i ∈ range h, ((i:ℝ)+1)*((h:ℝ)-i)) + ∑ i ∈ range h, ((i:ℝ)+1) := by
        rw [← sum_add_distrib]
        exact sum_congr rfl (fun _ _ => by ring)
      rw [hsum, ih.2, lin]
      ring

#print axioms gap
#print axioms localCharge
#print axioms unitPrice
#print axioms bitPrice
#print axioms triangular
end DigitCosts
