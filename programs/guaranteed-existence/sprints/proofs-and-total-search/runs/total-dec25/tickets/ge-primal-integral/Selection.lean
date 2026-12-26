import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace JointSelection
open Finset

/-- The same finite draw prices two resources and avoids every bad survivor.
    A high-cover occurrence is charged the barrier in the support account. -/
theorem select {I : Type*} (s : Finset I) (ne : s.Nonempty)
    (support mass : I → ℝ) (bad : I → Prop)
    (sp : ∀ i ∈ s, 0 ≤ support i)
    (mp : ∀ i ∈ s, 0 ≤ mass i)
    {a b barrier : ℝ} (ha : 0 < a) (hb : 0 < b)
    (sa : ∑ i ∈ s, support i ≤ s.card * a)
    (mb : ∑ i ∈ s, mass i ≤ s.card * b)
    (penalty : ∀ i ∈ s, bad i → barrier ≤ support i)
    (cap : 2*a < barrier) :
    ∃ i ∈ s, ¬bad i ∧ support i ≤ 2*a ∧ mass i ≤ 2*b := by
  have sum : ∑ i ∈ s, (b * support i + a * mass i) ≤ ∑ _i ∈ s, (2*a*b) := by
    rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_const, nsmul_eq_mul]
    nlinarith [mul_le_mul_of_nonneg_left sa hb.le, mul_le_mul_of_nonneg_left mb ha.le]
  have good : ∃ i ∈ s, b * support i + a * mass i ≤ 2*a*b := by
    by_contra! h
    exact (not_lt_of_ge sum) (sum_lt_sum_of_nonempty ne h)
  obtain ⟨i, hi, ok⟩ := good
  have small : support i ≤ 2*a := by
    apply le_of_mul_le_mul_left _ hb
    nlinarith [mul_nonneg ha.le (mp i hi)]
  refine ⟨i, hi, ?_, small, ?_⟩
  · exact fun h => (not_le_of_gt cap) ((penalty i hi h).trans small)
  · apply le_of_mul_le_mul_left _ ha
    nlinarith [mul_nonneg hb.le (sp i hi)]

#print axioms select
end JointSelection
