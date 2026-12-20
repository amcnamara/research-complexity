import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Collective

/-- Two configurations related by exchanging the first two bits have the
same reference weight even after an arbitrary population-count tilt.
The perturbation changes their signed score while preserving that weight. -/
theorem swap (w r h : ℝ) :
    w*(1+r*h) + w*(1+r*(-h)) = 2*w ∧
    h*(w*(1+r*h)) + (-h)*(w*(1+r*(-h))) = r*h^2*(2*w) := by
  constructor <;> ring

/-- A shared distribution of the statistic lets us lift conditional
TV costs.  The inputs are pointwise differences of conditional masses. -/
theorem lift {I X : Type*} [Fintype I] [Fintype X]
    (p : I → ℝ) (u : I → X → ℝ) (e : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hu : ∀ i, ∑ x, |u i x| ≤ 2*e) :
    ∑ x, |∑ i, p i * u i x| ≤ 2*e := by
  calc
    _ ≤ ∑ x, ∑ i, |p i * u i x| :=
      Finset.sum_le_sum fun x _ => Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i, p i * ∑ x, |u i x| := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Finset.mul_sum, abs_mul, abs_of_nonneg (hp i)]
    _ ≤ ∑ i, p i * (2*e) :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hu i) (hp i)
    _ = 2*e := by rw [← Finset.sum_mul, hn, one_mul]

#print axioms swap
#print axioms lift
end Collective
