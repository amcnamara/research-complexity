import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset

namespace FiniteActionCheck

/-- One endpoint comparison suffices after geometric reweighting. -/
theorem endpoint (a : ℕ → ℝ) (r : ℝ) (n : ℕ)
    (hr : 0 < r) (h : r^n * a n ≤ a 0) :
    (∑ j ∈ range n, r^j * a (j+1)) ≤
      (∑ j ∈ range n, r^j * a j) / r := by
  rw [le_div_iff₀ hr, mul_comm, mul_sum]
  simp_rw [← mul_assoc, ← pow_succ']
  have h1 := sum_range_succ (fun i => r^i * a i) n
  have h2 := sum_range_succ' (fun i => r^i * a i) n
  rw [pow_zero, one_mul] at h2
  linarith only [h1, h2, h]

/-- A probability law and a real scalar target: taking the positive
part can only decrease the error pointwise. -/
theorem clip (x p : ℝ) (hp : 0 ≤ p) : |max x 0 - p| ≤ |x - p| := by
  by_cases h : 0 ≤ x
  · rw [max_eq_left h]
  · rw [max_eq_right (le_of_not_ge h), abs_of_nonpos (by linarith),
        abs_of_nonpos (by linarith)]
    linarith

/-- The absolute error caused by scaling the positive part to mass
one is bounded by the old absolute error. -/
theorem renormalize (v err : ℝ) (hv : 0 < v) (he : |v - 1| ≤ err) :
    |1 / v - 1| * v ≤ err := by
  calc
    _ = |1 / v - 1| * |v| := by rw [abs_of_pos hv]
    _ = |1 - v| := by rw [← abs_mul, sub_mul, div_mul_cancel₀ _ hv.ne', one_mul]
    _ ≤ err := by rw [abs_sub_comm]; exact he

#print axioms endpoint
#print axioms clip
#print axioms renormalize
end FiniteActionCheck
