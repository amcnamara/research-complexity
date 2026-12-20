import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace LinearCheck

/-- Tail coefficients can be negative. Positive diagonal entries and the
    sum of all such entries give the needed lower bound. -/
theorem trim {ι : Type} [Fintype ι] (w c h : ι → ℝ) (b r d : ℝ)
    (full : 1-d ≤ ∑ i, w i * h i)
    (tail : ∀ i, c i ≤ b) (pos : ∀ i, 0 ≤ h i)
    (mass : ∑ i, h i ≤ r) (hb : 0 ≤ b) :
    1-d-b*r ≤ ∑ i, (w i-c i)*h i := by
  have H : ∑ i, c i*h i ≤ b*r := by
    apply le_trans _ (mul_le_mul_of_nonneg_left mass hb)
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (tail i) (pos i)
  simp only [sub_mul, Finset.sum_sub_distrib]
  linarith only [full, H]

/-- The positive part of measured excess cannot be cancelled by any
    pointwise nonnegative failure completion. -/
theorem excess {ι : Type} [Fintype ι] (a p q : ι → ℝ)
    (success : ∀ i, a i ≤ q i) :
    ∑ i, max (a i - p i) 0 ≤ ∑ i, max (q i - p i) 0 := by
  refine Finset.sum_le_sum fun i _ => max_le_max ?_ le_rfl
  linarith only [success i]

#print axioms trim
#print axioms excess
end LinearCheck
