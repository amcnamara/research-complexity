import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A variable-denominator count correction, including a < k. -/
namespace Cover
noncomputable section
open Finset

def fall (a : ℝ) : ℕ → ℝ
  | 0 => 1
  | j+1 => fall a j * (a - j)

theorem denom (b : ℝ) (k : ℕ) (h : (k:ℝ) ≤ b) : 0 < fall b k := by
  induction k with
  | zero => simp [fall]
  | succ k ih =>
    rw [Nat.cast_succ] at h
    rw [fall]
    exact mul_pos (ih (by linarith)) (by linarith)

theorem repair (a b : ℝ) (k : ℕ) (h : (k:ℝ) ≤ b) :
    fall a k / fall b k + (b-a)*(∑ j ∈ range k, fall a j / fall b (j+1)) = 1 := by
  induction k with
  | zero => simp [fall]
  | succ k ih =>
    rw [Nat.cast_succ] at h
    have hb : (k:ℝ) ≤ b := by linarith
    have hden := ne_of_gt (denom b k hb)
    have hstep : b - (k:ℝ) ≠ 0 := by linarith
    have ht : fall a (k+1) / fall b (k+1) + (b-a)*(fall a k / fall b (k+1)) =
        fall a k / fall b k := by
      rw [fall, fall]
      field_simp
      ring
    rw [sum_range_succ, mul_add, ← add_assoc, add_right_comm, ht]
    exact ih hb

#print axioms denom
#print axioms repair
end
end Cover
