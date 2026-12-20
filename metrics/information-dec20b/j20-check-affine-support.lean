import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace AffineCheck
open Finset

/-- Truncate the *total* defect. A flag anywhere covers the left side
without having to extend the log partition to missing fibers. -/
theorem defect {I : Type*} (s : Finset I) (e : I → ℝ) (D : ℝ)
    (he : ∀ i, 0 ≤ e i)
    (finite : (∀ i ∈ s, e i < 1) → |D| ≤ 2 * ∑ i ∈ s, e i) :
    min 1 |D| ≤ 2 * ∑ i ∈ s, e i := by
  by_cases h : ∀ i ∈ s, e i < 1
  · exact (min_le_right _ _).trans (finite h)
  push_neg at h
  obtain ⟨i, hi, one⟩ := h
  have hsum := single_le_sum (f := e) (fun j _ => he j) hi
  exact (min_le_left _ _).trans (by linarith)

/-- A bounded defect integrated against a finite state distribution.
The second bound for each shift is the bounded-test TV estimate. -/
theorem average {I X : Type*} (s : Finset I) (a : Finset X)
    (p : X → ℝ) (e : I → X → ℝ) (b : I → ℝ) (d : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hs : ∑ x ∈ a, p x = 1)
    (h : ∀ x, d ≤ 2 * ∑ i ∈ s, e i x)
    (hb : ∀ i, ∑ x ∈ a, p x * e i x ≤ b i) :
    d ≤ 2 * ∑ i ∈ s, b i := by
  calc
    d = ∑ x ∈ a, p x * d := by rw [← sum_mul, hs, one_mul]
    _ ≤ ∑ x ∈ a, p x * (2 * ∑ i ∈ s, e i x) := by
      exact sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (h x) (hp x)
    _ = 2 * ∑ i ∈ s, ∑ x ∈ a, p x * e i x := by
      rw [sum_comm (s := s)]
      simp_rw [mul_left_comm (p _) (2 : ℝ), mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => hb i) (by exact zero_le_two)

/-- Fraction of labels which exceed a shared reserve threshold. -/
theorem overflow {I : Type*} (s : Finset I) (p m : I → ℝ) (t : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hm : ∀ i, 0 ≤ m i) :
    t * (∑ i ∈ s with t < m i, p i) ≤ ∑ i ∈ s, m i * p i := by
  rw [mul_sum, sum_filter]
  apply sum_le_sum
  intro i _
  split
  · exact mul_le_mul_of_nonneg_right (le_of_lt (by assumption)) (hp i)
  · exact mul_nonneg (hm i) (hp i)

#print axioms defect
#print axioms average
#print axioms overflow
end AffineCheck
