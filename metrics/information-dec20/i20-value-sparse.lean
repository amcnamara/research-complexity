import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SparseReport

/-- On a common posterior cell a single decision optimal for the
original posterior works for all refinements, up to the mean TV debit. -/
theorem collapse {ι Z : Type} [Fintype ι] (v w err : ι → ℝ)
    (gain : ι → Z → ℝ) (base : Z → ℝ) (chosen : ι → Z) (best : Z)
    (sel : ∀ i, 0 ≤ v i) (pos : ∀ i, 0 ≤ w i) (opt : ∀ z, base z ≤ base best)
    (close : ∀ i z, |gain i z - base z| ≤ err i) :
    (∑ i, v i * gain i (chosen i)) - (∑ i, v i * base best) ≤
      ∑ i, v i * err i ∧
    (∑ i, w i * base best) - (∑ i, w i * gain i best) ≤
      ∑ i, w i * err i := by
  constructor
  · rw [← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i _
    rw [← mul_sub]
    apply mul_le_mul_of_nonneg_left _ (sel i)
    linarith [(abs_le.mp (close i (chosen i))).2, opt (chosen i)]
  · rw [← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i _
    rw [← mul_sub]
    apply mul_le_mul_of_nonneg_left _ (pos i)
    linarith [(abs_le.mp (close i best)).1]

/-- Target, sampled actual, sampled envelope, full envelope and
the attainable full-index score. -/
theorem transfer (t z s f r d g : ℝ)
    (target : t-z ≤ d) (sample : z-s ≤ d)
    (drift : s-f ≤ d) (full : f-r ≤ g) (size : g ≤ d) :
    t-r ≤ 4*d := by linarith

#print axioms collapse
#print axioms transfer
end SparseReport
