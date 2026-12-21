import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UniformReadout
open Complex

/-- The entry from bit x to its complement under Y. -/
def yEntry (x : Bool) : ℂ := if x then -I else I

/-- Average of tensor words from x to its complement, weighting Y by i.
    The two terms extend the tail by X and Y respectively. -/
noncomputable def weighted : List Bool → ℂ
  | [] => 1
  | x :: xs => (weighted xs + I * yEntry x * weighted xs) / 2

/-- Only the input of all ones contributes to the directed sum. -/
theorem directed (xs : List Bool) :
    weighted xs = if xs.all id then (1 : ℂ) else 0 := by
  induction xs with
  | nil => simp [weighted]
  | cons x xs ih =>
    cases x
    · simp [weighted, yEntry, I_mul_I]
    · simp [weighted, yEntry, ih, I_mul_I]

/-- Exact normalization of the weights for the first Z. -/
theorem firstZ (b : ℕ) :
    (∑ j ∈ Finset.range b, ((2 : ℝ)/3)^j / 3) = 1-(2/3)^b := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [Finset.sum_range_succ, ih, pow_succ]
    ring

theorem bern (b : ℕ) (p : ℝ) (ht : p ≤ 1) :
    1-(b:ℝ)*p ≤ (1-p)^b := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [pow_succ, Nat.cast_succ]
    have hn : 0 ≤ (b:ℝ) := Nat.cast_nonneg b
    nlinarith [mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr ht),
      mul_nonneg hn (sq_nonneg p)]

theorem quarter (n : ℕ) (p : ℝ) (ht : p ≤ 1)
    (small : (n:ℝ)*p ≤ 3/4) : 1/4 ≤ (1-p)^n := by
  linarith [bern n p ht]

#print axioms directed
#print axioms firstZ
#print axioms bern
#print axioms quarter
end UniformReadout
