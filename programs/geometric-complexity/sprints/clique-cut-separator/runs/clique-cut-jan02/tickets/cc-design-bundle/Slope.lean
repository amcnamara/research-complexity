import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! An affine crossing record on a pair of outside toggles.
    No coupling is assumed between the weights at different tests. -/
namespace CrossingRecord
open Finset

/-- On the higher crossing, safety after insertion bounds the excess
    from below if the absent reading is small. On the lower crossing,
    safety after deletion bounds it from above if the present reading
    is small. Thus one of those two tests must be lost. -/
theorem opposite (a hi lo eh el hzero hone lzero lone r : ℝ)
    (dh : hone - hzero = a - hi + eh)
    (dl : lone - lzero = a - lo + el)
    (sh : 0 ≤ hone) (sl : 0 ≤ lzero)
    (upper : eh ≤ r) (lower : -r ≤ el)
    (gap : 4*r < hi - lo) : r < hzero ∨ r < lone := by
  by_contra! small
  linarith [small.1, small.2]

/-- If much of the lower comparison is charged to safe records, one
    record must lie in the window. The rest of the bill can be dropped. -/
theorem light {I : Type*} [Fintype I] (w f : I → ℝ) (r : ℝ)
    (nonneg : ∀ i, 0 ≤ w i)
    (small : ∑ i, w i * f i < (∑ i, w i)*r) :
    ∃ i, 0 < w i ∧ f i < r := by
  by_contra! big
  rw [sum_mul] at small
  apply (not_le_of_gt small)
  refine sum_le_sum (fun i _ => ?_)
  rcases (nonneg i).eq_or_lt with h | h
  · rw [← h, zero_mul, zero_mul]
  · exact mul_le_mul_of_nonneg_left (big i h) (nonneg i)

#print axioms opposite
#print axioms light
end CrossingRecord
