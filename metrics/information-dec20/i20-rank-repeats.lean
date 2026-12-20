import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Repeats
open Finset

/-- At any fixed cut, for one tensor entry, the lifted terms telescope
through that cut and all later inserts contribute zero. -/
theorem telescope (D Y : ℕ → ℝ) (cut : ℕ)
    (base : D 0 = Y 0)
    (correct : ∀ i, i < cut → D (i+1) = Y (i+1) - Y i)
    (silent : ∀ i, cut ≤ i → D (i+1) = 0)
    (n : ℕ) : ∑ i ∈ range (n+1), D i = Y (min n cut) := by
  induction n with
  | zero => simp [base]
  | succ n ih =>
    rw [sum_range_succ, ih]
    by_cases h : n < cut
    · rw [correct n h, min_eq_left h.le, min_eq_left h]
      exact add_sub_cancel _ _
    · have e := Nat.le_of_not_gt h
      rw [silent n e, min_eq_right e, min_eq_right (Nat.le.step e), add_zero]

/-- A derivative rule exact through degree R applied to a polynomial
whose constant and linear coefficients vanish. -/
theorem silentLift {ι : Type*} [Fintype ι] (w t : ι → ℝ) (R : ℕ)
    (c : ℕ → ℝ) (hc : c 1 = 0)
    (rule : ∀ d ≤ R, ∑ i, w i * (t i)^d = if d = 1 then 1 else 0) :
    ∑ i, w i * (∑ d ∈ range (R+1), c d * (t i)^d) = 0 := by
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro d hd
  have h : d ≤ R := Nat.le_of_lt_succ (mem_range.mp hd)
  simp_rw [mul_left_comm (w _) (c d), ← mul_sum]
  rw [rule d h]
  split
  · subst d
    simp [hc]
  · simp

/-- Truncating a small list of exceptional coordinates does not lose
much of a diffuse target. Closeness there would force a large contrast. -/
theorem contrast (mass discrepancy observed d : ℝ) (hd : 0 < d)
    (good : 7*d/8 ≤ mass) (miss : discrepancy < d/8)
    (test : mass - observed ≤ discrepancy)
    (tail : observed ≤ (d + discrepancy)/2) : False := by
  linarith

#print axioms telescope
#print axioms silentLift
#print axioms contrast
end Repeats
