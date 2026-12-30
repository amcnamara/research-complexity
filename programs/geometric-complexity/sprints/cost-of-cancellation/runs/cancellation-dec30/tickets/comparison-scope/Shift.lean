import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Shift

open Finset

/-- For a fixed path column, each term observes one finite row pattern.
The signed row weights may be negative, but every observed fiber has
nonnegative mass. This is enough to lower-bound the signed extra slack. -/
theorem column {Row Term Pattern : Type} [Fintype Row] [Fintype Term]
    [Fintype Pattern] [DecidableEq Pattern]
    (w edges extra : Row → ℝ) (s p : ℝ)
    (observe : Term → Row → Pattern) (cost : Term → Pattern → ℝ)
    (mass : ∑ r, w r = 1) (moment : ∑ r, w r * edges r = s - p)
    (fiber : ∀ j a, 0 ≤ ∑ r, if observe j r = a then w r else 0)
    (pos : ∀ j a, 0 ≤ cost j a)
    (factor : ∀ r, s - 1 - edges r + extra r = ∑ j, cost j (observe j r)) :
    1 - p ≤ ∑ r, w r * extra r := by
  have hterm (j : Term) : 0 ≤ ∑ r, w r * cost j (observe j r) := by
    have h : 0 ≤ ∑ a, (∑ r, if observe j r = a then w r else 0) * cost j a :=
      sum_nonneg fun a _ => mul_nonneg (fiber j a) (pos j a)
    simp only [sum_mul] at h
    rw [sum_comm] at h
    simpa [ite_mul] using h
  have h : 0 ≤ ∑ r, w r * (s - 1 - edges r + extra r) := by
    simp only [factor, mul_sum]
    rw [sum_comm]
    exact sum_nonneg fun j _ => hterm j
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mass, moment] at h
  linarith

#print axioms column

end Shift
