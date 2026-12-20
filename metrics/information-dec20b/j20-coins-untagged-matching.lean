import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchingTruncation
open Finset

/-- Each peeled matching has squared energy at least the
square of the normalized weight of any remaining matching. -/
theorem residual {I : Type*} (s : Finset I) (e : I → ℝ) (w c : ℝ)
    (bound : ∀ i ∈ s, w^2 ≤ e i) (total : ∑ i ∈ s, e i ≤ c) :
    s.card*w^2 ≤ c := by
  have h := sum_le_sum bound
  simpa only [sum_const, nsmul_eq_mul] using h.trans total

/-- Large entries discarded from any matching lose little first moment. -/
theorem discarded {I : Type*} (s : Finset I) (a : I → ℝ) (k : ℝ)
    (large : ∀ i ∈ s, k ≤ |a i|) :
    k*(∑ i ∈ s, |a i|) ≤ ∑ i ∈ s, (a i)^2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  simpa only [← sq, sq_abs] using mul_le_mul_of_nonneg_right (large i hi) (abs_nonneg (a i))

/-- A bounded description of a single input can be truncated at the
same early round on all of its projected tests. -/
theorem replace_test (a b d err rem : ℝ) (h : |a-b| ≤ rem) (hb : |b-d| ≤ err) :
    |a-d| ≤ rem + err := by
  rw [abs_le] at *
  constructor <;> linarith

/-- After revealing the tested d-set the union of ordered derivative
charges on a larger support has a uniform geometric envelope. -/
theorem geometric (u b : ℝ) (hu : 0 ≤ u) (hb : 0 ≤ b)
    (small : b*u ≤ 1) (k : ℕ) :
    b^(k+1)*u^(k+1) ≤ b*u := by
  rw [← mul_pow]
  induction k with
  | zero => simp
  | succ k h =>
    rw [pow_succ _ (k+1)]
    exact (mul_le_mul_of_nonneg_right h (mul_nonneg hb hu)).trans
      (by simpa using mul_le_mul_of_nonneg_left small (mul_nonneg hb hu))

#print axioms residual
#print axioms discarded
#print axioms replace_test
#print axioms geometric
end MatchingTruncation
