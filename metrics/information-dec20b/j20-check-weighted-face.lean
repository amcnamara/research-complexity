import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace CheckWeighted
open Finset

/-- A table pulled back from two binary coordinates needs only one edge. -/
theorem twoBit (a b c d x y : ℝ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    a + (b-a)*x + (c-a)*y + (d-b-c+a)*x*y =
    if x = 0 then (if y = 0 then a else c) else (if y = 0 then b else d) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num
  ring

/-- The same mark on both factors preserves the original square-root term. -/
theorem decompose (a b c d : ℝ) (h : a^2+b^2 = 1)
    (hc : c = a*d) : a*c + b*(b*d) = d := by
  linear_combination a*hc + d*h

/-- Support-function argument for the retained cost. -/
theorem dual (R V M : ℝ)
    (h : ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
      (a*R + b*V)^2 ≤ M*(a^2+b^2))
    (hr : 0 ≤ R) (hv : 0 ≤ V) (hm : 0 ≤ M) :
    R^2 + V^2 ≤ M := by
  have hh := h R V hr hv
  rw [← pow_two, ← pow_two] at hh
  by_contra! hx
  nlinarith [mul_pos (show 0 < R^2+V^2 by linarith)
    (show 0 < R^2+V^2-M by linarith)]

end CheckWeighted
#print axioms CheckWeighted.twoBit
#print axioms CheckWeighted.decompose
#print axioms CheckWeighted.dual
