import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BranchCheck

/-- Apply to a unit vector with w(i,j) = x_i * x_j and A = H + λ J. -/
theorem full {ι : Type} [Fintype ι] (w A M : ι → ℝ) (ρ : ℝ)
    (unit : ∀ i, w i ≤ 1) (dom : ∀ i, M i ≤ A i)
    (mass : ∑ i, (A i - M i) < ρ)
    (gap : ρ ≤ ∑ i, w i * A i) :
    0 < ∑ i, w i * M i := by
  have h : ∑ i, (w i * A i - w i * M i) ≤ ∑ i, (A i - M i) := by
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← mul_sub]
    exact mul_le_of_le_one_left (sub_nonneg.mpr (dom i)) (unit i)
  rw [Finset.sum_sub_distrib] at h
  linarith only [mass, gap, h]

/-- A high-tag moment, after multiplication by v, is quadratic at most. -/
theorem high (a b c t : ℝ) (f : ℝ → ℝ) (shape : ∀ s, f s = a*s^2+b*s+c) :
    f t - 3*f (t+1) + 3*f (t+2) - f (t+3) = 0 := by
  simp only [shape]
  ring

#print axioms full
#print axioms high
end BranchCheck
