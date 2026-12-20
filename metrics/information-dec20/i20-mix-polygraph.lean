import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Finset
namespace PolyGraph

/-- First-order comparison after removing high negative modes.
Both the lost energy and nuclear residual are nonnegative. -/
theorem spectral (e w l c d : ℝ)
    (he : 0 < e) (hw : 0 ≤ w) (hl : 0 ≤ l)
    (test : e*w/2 + l ≤ c*e^2+d) :
    l ≤ c*e^2+d ∧ w ≤ 2*(c*e^2+d)/e := by
  constructor
  · nlinarith [mul_nonneg he.le hw]
  · rw [le_div_iff₀ he]
    nlinarith

/-- Testing two indices in one short-diameter cell after deleting
large residual diagonal entries. x,y are diagonal entries of a
positive Gram and b the between-entry. r is signed leakage. -/
theorem packed (x y b r t : ℝ) (ht : 0 < t)
    (hx : t ≤ x) (hy : t ≤ y)
    (close : x+y-2*b ≤ t)
    (small : |r| ≤ t/4) : b+r ≠ 0 := by
  have h := (abs_le.mp small).1
  linarith

/-- Summation of charges paid by deleting high-information vertices. -/
theorem charges (n : ℕ) (pot cost : ℕ → ℝ) (last : 0 ≤ pot n)
    (step : ∀ i < n, pot (i+1) + cost i ≤ pot i) :
    ∑ i ∈ range n, cost i ≤ pot 0 := by
  have h : ∑ i ∈ range n, cost i ≤
      ∑ i ∈ range n, (pot i-pot (i+1)) := by
    refine sum_le_sum fun i hi => ?_
    linarith [step i (mem_range.mp hi)]
  rw [sum_range_sub'] at h
  linarith

#print axioms spectral
#print axioms packed
#print axioms charges
end PolyGraph
