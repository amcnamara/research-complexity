import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Paired
open Finset

-- At least one endpoint is padding. This includes both endpoints selected.
theorem endpoint (p q : ℝ) (h : p = 1 ∨ q = 1) : p+q-1 = p*q := by
  rcases h with rfl | rfl <;> ring

-- Every padding-exclusive pair absorbs one deterministic selection.
theorem budget (S : Finset ℕ) (p q : ℕ → ℝ) (outside common size pad : ℝ)
    (h : ∀ i ∈ S, p i = 1 ∨ q i = 1)
    (hsize : outside + common + (∑ i ∈ S, (p i + q i)) = size)
    (hpad : common + (S.card : ℝ) = pad) :
    outside + (∑ i ∈ S, p i * q i) = size - pad := by
  have he : ∑ i ∈ S, p i * q i = ∑ i ∈ S, (p i + q i - 1) :=
    sum_congr rfl fun i hi => (endpoint (p i) (q i) (h i hi)).symm
  rw [he, sum_sub_distrib]
  simp only [sum_const, nsmul_eq_mul, mul_one]
  linarith

-- The singleton weights of the new component are determined by two rows.
theorem observed (S : Finset ℕ) (m x p q : ℕ → ℝ)
    (h : ∀ i ∈ S, p i = 1 ∨ q i = 1) :
    (∑ i ∈ S, m i * (p i * q i) * x i) =
      (∑ i ∈ S, m i * p i * x i) + (∑ i ∈ S, m i * q i * x i)
      - (∑ i ∈ S, m i * x i) := by
  rw [← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i hi
  rw [← endpoint _ _ (h i hi)]
  ring

-- One budget holds for every observable including every edge.
theorem combine (S T : Finset ℕ) (m x : ℕ → ℝ) (f : ℕ → ℕ → ℝ)
    (h : ∀ i ∈ S, ∑ j ∈ T, f j i = 1) :
    ∑ j ∈ T, ∑ i ∈ S, m i * f j i * x i = ∑ i ∈ S, m i * x i := by
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [← sum_mul, ← mul_sum, h i hi, mul_one]

-- Bound the normalized frequency without dividing a zero slot.
theorem positiveFloor (b unit mass single : ℝ)
    (hm : mass ≤ 2*unit) (hx : unit ≤ b*single) :
    mass ≤ (2*b)*single := by
  linarith

#print axioms endpoint
#print axioms budget
#print axioms observed
#print axioms combine
#print axioms positiveFloor
end Paired
