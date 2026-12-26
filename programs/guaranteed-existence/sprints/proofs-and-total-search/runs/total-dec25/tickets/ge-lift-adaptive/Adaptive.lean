import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite implications for deficit and projection tests. -/
namespace AdaptivePrices
open Finset
noncomputable section

/-- One threshold, after subtracting slack g from each reward.
d is the signed count difference, s the cardinality, L the discrepancy budget. -/
theorem oneCut (L d s g : ℝ) (g0 : 0 < g) (s0 : 0 ≤ s) (L0 : 0 ≤ L)
    (bound : (max d 0)^2 ≤ L*s) : d - g*s ≤ L/(4*g) := by
  apply (le_div_iff₀ (by linarith : 0 < 4*g)).2
  by_cases h : d ≤ 0
  · have D : d-g*s ≤ 0 := sub_nonpos.mpr (h.trans (mul_nonneg g0.le s0))
    exact (mul_nonpos_of_nonpos_of_nonneg D (by linarith)).trans L0
  rw [max_eq_left (le_of_not_ge h)] at bound
  have sp : 0 < s := by
    by_contra! bad
    have : d^2 ≤ 0 := bound.trans (mul_nonpos_of_nonneg_of_nonpos L0 bad)
    nlinarith
  apply le_of_mul_le_mul_right _ sp
  nlinarith only [bound, sq_nonneg (d - 2*g*s)]

/-- Integrating finitely many threshold intervals and choosing the slack.
Each term length multiplies its actual signed coefficient sum. -/
theorem layerBound {X : Type*} (I : Finset X) (length gap size : X → ℝ)
    (h L μ Δ : ℝ) (L0 : 0 ≤ L) (μ0 : 0 < μ) (D0 : 0 < Δ)
    (width : ∑ i ∈ I, length i = h)
    (time : ∀ i ∈ I, 0 ≤ length i) (count : ∀ i ∈ I, 0 ≤ size i)
    (disc : ∀ i ∈ I, (max (gap i) 0)^2 ≤ L * size i) :
    (∑ i ∈ I, length i * (gap i - Δ/(2*μ)*size i)) ≤ h * (μ*L/(2*Δ)) := by
  have g0 : 0 < Δ/(2*μ) := div_pos D0 (by linarith)
  have eq : L/(4*(Δ/(2*μ))) = μ*L/(2*Δ) := by
    field_simp
    ring
  rw [← width, sum_mul]
  refine sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left ?_ (time i hi))
  rw [← eq]
  exact oneCut L (gap i) (size i) _ g0 (count i hi) L0 (disc i hi)

/-- Evaluate the signed test on the whole law from the lower-tail set. -/
theorem scoreAtLaw {X : Type*} (C D : Finset X) (x : X → ℝ) (m μ Δ d : ℝ)
    (μ0 : 0 < μ) (total : ∑ i ∈ C, x i = m*μ)
    (deficit : ∑ i ∈ D, (μ-x i) = m*Δ)
    (density : (D.card : ℝ) = m*d) :
    (∑ i ∈ C, (d-Δ/(2*μ))*x i) - ∑ i ∈ D, x i = m * Δ/2 := by
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, density] at deficit
  rw [← mul_sum, total]
  have w : ∑ i ∈ D, x i = m*d*μ - m*Δ := by linarith
  rw [w]
  field_simp
  ring

/-- The price dichotomy in (4). The supplied estimates are (5) with
the exceptional contributions bounded, and the fiber Cauchy inequality.
Here p = q/(q-r) and U, W are the two upper budgets. -/
theorem projected (a b e q p U W c : ℝ)
    (b0 : 0 ≤ b) (p1 : 1 ≤ p) (eq : a = e+b) (e0 : 0 ≤ e)
    (first : a^2-b^2 ≤ U) (second : p*a^2-q*b^2 ≤ W)
    (q1 : 1 < q) (u : U*(q-1) ≤ c*(q+3)) (w : W ≤ p*c) :
    e^2 ≤ c := by
  subst a
  by_cases h : 2*e ≤ (q-1)*b
  · apply le_of_mul_le_mul_right _ (show 0 < q+3 by linarith)
    have f := mul_le_mul_of_nonneg_right first (sub_nonneg.mpr q1.le)
    have he := mul_le_mul_of_nonneg_right h (show 0 ≤ 2*e by linarith)
    linarith only [u, f, he]
  · apply le_of_mul_le_mul_left _ (show 0 < p by linarith)
    have hb := mul_le_mul_of_nonneg_right (le_of_not_ge h) b0
    have he := mul_le_mul_of_nonneg_left p1
      (show 0 ≤ 2*e*b+b^2 by nlinarith [mul_nonneg e0 b0])
    linarith only [he, hb, second, w]

end
end AdaptivePrices

#print axioms AdaptivePrices.oneCut
#print axioms AdaptivePrices.layerBound
#print axioms AdaptivePrices.scoreAtLaw
#print axioms AdaptivePrices.projected
