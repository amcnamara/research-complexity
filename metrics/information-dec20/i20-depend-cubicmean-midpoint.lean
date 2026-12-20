import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace CubicMidpoint
open Finset

/-- Restriction to the chord t = 0 ... 1, derivative at both endpoints. -/
theorem chord (a b c d : ℝ) :
    a + b/2 + c/4 + d/8 = (a + (a+b+c+d))/2 + (b-(b+2*c+3*d))/8 := by
  ring

/-- Average over the direction and its negative, with optimized pair signs. -/
theorem dropOffset (a b : ℝ) :
    |b| / 8 ≤ (|a/4 + b/8| + |a/4 - b/8|)/2 := by
  have h := abs_sub (a/4 + b/8) (a/4 - b/8)
  rw [show a/4 + b/8 - (a/4 - b/8) = b/4 by ring,
    abs_div, abs_of_pos (show (0:ℝ) < 4 by norm_num)] at h
  linarith

/-- Restricted norms need no independence among the selected entries. -/
theorem lift {I : Type} [Fintype I] (p r : I → ℝ) (u a : ℝ)
    (hu : 0 < u) (hp : ∀ i, 0 ≤ p i)
    (hn : ∀ i, 0 ≤ r i) (hr : ∀ i, r i ≤ u)
    (h : a * u^2 ≤ ∑ i, p i * r i ^ 2) :
    a * u ≤ ∑ i, p i * r i := by
  apply le_of_mul_le_mul_right _ hu
  rw [sum_mul, mul_assoc, ← pow_two]
  apply le_trans h
  apply sum_le_sum
  intro i _
  rw [mul_assoc, pow_two]
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (hr i) (hn i)) (hp i)

#print axioms chord
#print axioms dropOffset
#print axioms lift
end CubicMidpoint
