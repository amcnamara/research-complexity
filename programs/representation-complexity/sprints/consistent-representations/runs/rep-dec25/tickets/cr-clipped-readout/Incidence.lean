import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace RotationIncidence

/-- Quadratic term of the product exp(V) exp(U) exp(-V) exp(-U).
    Weight the whole expression by two so no half-scalar is needed. -/
theorem bracket {R : Type*} [Ring R] (U V : R) :
    V*V + U*U + (-V)*(-V) + (-U)*(-U) +
     2*(V*U + V*(-V) + V*(-U) + U*(-V) + U*(-U) + (-V)*(-U)) =
    2*(V*U - U*V) := by
  noncomm_ring

theorem band (prod floor q j c D u Z : ℝ)
    (hr : |prod - floor| ≤ 1) (hu : |u| ≤ Z)
    (hj : j = c+floor+D+u) (hd : |D-q| ≤ 1/2) :
    |(j-c-prod)-q| ≤ Z+2 := by
  rcases abs_le.mp hr with ⟨hr₁, hr₂⟩
  rcases abs_le.mp hu with ⟨hu₁, hu₂⟩
  rcases abs_le.mp hd with ⟨hd₁, hd₂⟩
  apply abs_le.mpr
  constructor <;> linarith

/-- The path uses fifteen changes of scale at each end and one crossing. -/
theorem largeStep {I : Type*} (s : Finset I) (f : I → ℝ) (hc : s.card = 31)
    (h : (0.29 : ℝ) ≤ ∑ i ∈ s, f i) : ∃ i ∈ s, 0.009 < f i := by
  by_contra! ha
  have H := Finset.sum_le_sum ha
  rw [Finset.sum_const, hc, nsmul_eq_mul] at H
  norm_num at H
  linarith

theorem jointBudget {I : Type*} (s : Finset I)
    (p : I → ℝ) (b : ℝ) (h : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ b)
    (hp : ∑ i ∈ s, p i = 1) : ∑ i ∈ s, (p i)^2 ≤ b := by
  calc
    _ ≤ ∑ i ∈ s, p i*b := by
      apply Finset.sum_le_sum
      intro i hi
      rw [sq]
      exact mul_le_mul_of_nonneg_left (h i hi).2 (h i hi).1
    _ = b := by rw [← Finset.sum_mul, hp, one_mul]

#print axioms bracket
#print axioms band
#print axioms largeStep
#print axioms jointBudget
end RotationIncidence
