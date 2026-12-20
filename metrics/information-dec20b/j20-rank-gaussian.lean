import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace GaussianWidth
open Finset

/-- If all selections of mass ≥ c have small signed mean defect, a set
    entirely above a larger defect has mass < c. Apply also to -defect. -/
theorem reselect {I : Type*} (w f : I → ℝ) (δ ε c : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hc : 0 < c) (hδε : δ < ε)
    (bound : ∀ A : Finset I, c ≤ ∑ i ∈ A, w i →
      (∑ i ∈ A, w i * f i) ≤ δ * ∑ i ∈ A, w i)
    (A : Finset I) (ha : ∀ i ∈ A, ε ≤ f i) :
    ∑ i ∈ A, w i < c := by
  by_contra! h
  have low : ε * ∑ i ∈ A, w i ≤ ∑ i ∈ A, w i * f i := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left (ha i hi) (hw i)
  exact (not_lt_of_ge (low.trans (bound A h)))
    (mul_lt_mul_of_pos_right hδε (hc.trans_le h))

/-- A positive missing Gaussian component strictly raises overlap
    wherever the target has remaining mass. -/
theorem restore (p q a : ℝ) (hp : q < p) (ha : 0 < a) :
    min p q < min p (q+a) := by
  rw [min_eq_right hp.le]
  exact lt_min hp (by linarith)

/-- Equality after projection rules out excess at a fiber point
    whenever marginal overlap already uses the proposal's full mass. -/
theorem fiber {I : Type*} [Fintype I] (p q : I → ℝ)
    (h : (∑ i, min (p i) (q i)) = ∑ i, q i) (j : I) : q j ≤ p j := by
  by_contra! bad
  have strict : (∑ i, min (p i) (q i)) < ∑ i, q i :=
    sum_lt_sum (fun i _ => min_le_right _ _)
      ⟨j, mem_univ j, lt_of_le_of_lt (min_le_left _ _) bad⟩
  exact (ne_of_lt strict) h

#print axioms reselect
#print axioms restore
#print axioms fiber
end GaussianWidth
