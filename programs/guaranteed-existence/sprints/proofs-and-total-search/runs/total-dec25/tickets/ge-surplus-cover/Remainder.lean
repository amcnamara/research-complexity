import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/-! The identity for arbitrary reciprocal proxies. In the application the
sequence begins at one, then contains the interpolated reciprocals. -/
namespace CoverRemainder
noncomputable section
open Finset

def fall (a : ℝ) : ℕ → ℝ
  | 0 => 1
  | j+1 => fall a j * (a - j)

theorem telescope (a b : ℝ) (g : ℕ → ℝ) (k : ℕ) :
    fall a k * g k +
    (b-a)*(∑ j ∈ range k, fall a j * g (j+1)) +
    (∑ j ∈ range k, fall a j * (g j - (b-j)*g (j+1))) = g 0 := by
  induction k with
  | zero => simp [fall]
  | succ k ih =>
    rw [sum_range_succ, sum_range_succ, fall]
    calc
      _ = fall a k * g k +
          (b-a)*(∑ j ∈ range k, fall a j * g (j+1)) +
          (∑ j ∈ range k, fall a j * (g j - (b-j)*g (j+1))) := by ring
      _ = _ := ih

#print axioms telescope
end
end CoverRemainder
