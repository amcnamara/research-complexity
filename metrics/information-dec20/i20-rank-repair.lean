import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace SignedCompiler
open Finset

/-- Conditioning on the last sign gives pointwise dominance. -/
theorem dominate (G m p n : ℝ) (hG : 0 < G)
    (hp : 0 ≤ p) (hn : 0 ≤ n) (identity : G * (p - n) = m) :
    2 * max m 0 / (G + 1) ≤ p / ((G+1)/(2*G)) := by
  have hu : max m 0 ≤ G*p := by
    apply max_le
    · nlinarith [mul_nonneg hG.le hn]
    · exact mul_nonneg hG.le hp
  rw [div_div_eq_mul_div]
  apply div_le_div_of_nonneg_right _ (by linarith)
  nlinarith

/-- Half absolute error relative to a signed target equals its negative
mass plus the deficit of overlap with the positive part. -/
theorem overlap {ι : Type*} [Fintype ι] (m q : ι → ℝ) (μ : ℝ)
    (nonneg : ∀ i, 0 ≤ q i) (norm : ∑ i, q i = 1)
    (mass : ∑ i, |m i| = 1 + 2*μ) :
    (∑ i, |m i-q i|)/2 = μ+1 - ∑ i, min (max (m i) 0) (q i) := by
  have h (i : ι) :
      |m i-q i| = |m i| + q i - 2*min (max (m i) 0) (q i) := by
    have hp := nonneg i
    rcases le_total (m i) 0 with h | h
    · rw [max_eq_right h, min_eq_left hp, abs_of_nonpos h,
          abs_of_nonpos (show m i - q i ≤ 0 by linarith)]
      ring
    · rw [max_eq_left h, abs_of_nonneg h]
      rcases le_total (m i) (q i) with t | t
      · rw [min_eq_left t, abs_of_nonpos (sub_nonpos.mpr t)]
        ring
      · rw [min_eq_right t, abs_of_nonneg (sub_nonneg.mpr t)]
        ring
  simp_rw [h]
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, mass, norm]
  ring

theorem relative (G V ε : ℝ) (h : V ≤ G) (hp : 1 ≤ V)
    (he : 0 ≤ ε) (bound : G ≤ (1+ε)*V) :
    1-(V+1)/(G+1) ≤ ε := by
  have pos : 0 < G+1 := by linarith
  rw [sub_le_comm]
  apply (le_div_iff₀ pos).mpr
  nlinarith [mul_nonneg he (sub_nonneg.mpr h)]

#print axioms dominate
#print axioms overlap
#print axioms relative
end SignedCompiler
