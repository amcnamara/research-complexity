import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace TypicalOrientation
open Finset

/-- The even completion has exterior count m and cap c'. The odd one
has count n and cap c. Competitors may tie in either maximum. -/
theorem clippedLevels (m n c c' : ℤ) (inc : m ≤ n ∧ n ≤ m+1)
    (step : c-1 ≤ c' ∧ c' ≤ c) :
    min n c = min m c' ∨ min n c = min m c' + 1 := by
  omega

/-- Exact separation of the even and odd products, in either direction. -/
theorem productGap : ∀ a b c d : Bool,
    let odds := (if a then 5 else 1) * (if b then 5 else 1) *
      (if c then 5 else 1) * (if d then 5 else 1)
    odds ≤ 5 ∨ 25 ≤ odds := by
  decide +kernel

/-- Ties or clipping outside the radius-two neighborhood do not matter.
All local comparisons use the original winning center. -/
theorem neighborhood (lo hi cap winner runner nearby other : ℝ)
    (low : lo ≤ winner) (high : winner ≤ hi) (margin : hi+6 ≤ cap)
    (gap : runner < lo-12) (move : winner-6 ≤ nearby ∧ nearby ≤ winner+6)
    (comp : other ≤ runner+6) :
    other < nearby ∧ nearby ≤ cap := by
  constructor <;> linarith

/-- For a sequence of product replacements, a cap on the total change
controls the total probability of the exceptional sign under the
intermediate exterior laws. -/
theorem shiftedFailures {I : Type} [Fintype I] (change failure : I → ℝ)
    (h a b budget : ℝ) (step : ∀ i, h*(a-b*failure i) ≤ change i)
    (total : ∑ i, change i ≤ budget) :
    h*a*(Fintype.card I : ℝ) - budget ≤ h*b*∑ i, failure i := by
  have H := (sum_le_sum (s := univ) fun i _ => step i).trans total
  simp only [← mul_sum, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul] at H
  linarith

#print axioms clippedLevels
#print axioms productGap
#print axioms neighborhood
#print axioms shiftedFailures
end TypicalOrientation
