import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace GiantShift
open Finset

/-- Avoiding either of two well separated optima and repairing one hit
give two different lower bounds for the same gain. -/
theorem combine (gain p r b : ℝ) (hb : 0 ≤ b)
    (far : p * (2-r) ≤ gain) (one : p * (1+b*r) ≤ gain) :
    p * (1+b/(1+b)) ≤ gain := by
  have pos : 0 < 1+b := by linarith
  apply (mul_le_mul_iff_of_pos_right pos).mp
  calc
    _ = b * (p * (2-r)) + p * (1+b*r) := by field_simp; ring
    _ ≤ b * gain + gain := add_le_add (mul_le_mul_of_nonneg_left far hb) one
    _ = _ := by ring

/-- Average out the single-step offset in the forced fraction without
assuming that adjacent graph orders have asymptotically equal values. -/
theorem average (f : ℕ → ℝ) (n : ℕ) (c k err : ℝ)
    (h : ∀ i < n, c - err ≤ f (i+1) + k * f i)
    (left : 0 ≤ f 0) (right : f n ≤ 1) :
    (n : ℝ) * (c - err) - 1 ≤ (1+k) * ∑ i ∈ range n, f i := by
  have s := sum_le_sum (s := range n) (fun i hi => h i (mem_range.mp hi))
  rw [sum_const, card_range, nsmul_eq_mul, sum_add_distrib, ← mul_sum] at s
  have t := sum_range_succ' f n
  rw [sum_range_succ] at t
  linarith

/-- A lower bound on the averaged fraction also controls the
average two-vertex term, without a concentration assumption. -/
theorem square (f : ℕ → ℝ) (n : ℕ) (a e : ℝ) (ha : 0 ≤ a)
    (h : (n : ℝ) * (a-e) ≤ ∑ i ∈ range n, f i) :
    (n : ℝ) * (a^2-2*a*e) ≤ ∑ i ∈ range n, (f i)^2 := by
  have lo := sum_le_sum (s := range n)
    (f := fun i => 2*a*f i - a^2) (g := fun i => (f i)^2)
    (fun i _ => by
      change 2*a*f i - a^2 ≤ (f i)^2
      linarith only [sq_nonneg (f i-a)])
  rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, ← mul_sum] at lo
  linarith [mul_le_mul_of_nonneg_left h ha]

/-- Uniform margin from lower and upper enclosures. -/
theorem margin (f f0 t t1 o o1 : ℝ)
    (hf : f0 ≤ f) (h0 : 0 ≤ f0) (ht : t ≤ t1) (hn : 0 ≤ t)
    (ho : o ≤ o1) (h1 : f0 ≤ o1)
    (box : 1/400 ≤ f0^2 - 2*t1*(o1-f0)) :
    1/400 ≤ f^2 + 2*t*(f-o) := by
  have hsq := mul_self_le_mul_self h0 hf
  have hprod : t*(o-f) ≤ t1*(o1-f0) :=
    (mul_le_mul_of_nonneg_left (sub_le_sub ho hf) hn).trans
      (mul_le_mul_of_nonneg_right ht (sub_nonneg.mpr h1))
  nlinarith

#print axioms combine
#print axioms average
#print axioms square
#print axioms margin
end GiantShift
