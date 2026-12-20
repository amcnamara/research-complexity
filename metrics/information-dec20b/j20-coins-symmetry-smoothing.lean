import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PhaseSmoothing
open Finset

/-- Contraction in (3) averaged over the random next site. -/
theorem exposure {I : Type*} (idx : Finset I) (cost H : I → ℝ)
    (k lam gap : ℝ) (hl : 0 ≤ lam) (hk : 0 < k) (hg : 0 ≤ gap)
    (total : 2*k*lam*idx.card ≤ ∑ i ∈ idx, cost i)
    (cap : ∀ i ∈ idx, cost i ≤ 2*k)
    (trivial : ∀ i ∈ idx, H i ≤ 1)
    (loss : ∀ i ∈ idx, k*lam ≤ cost i → H i ≤ 1-gap) :
    ∑ i ∈ idx, H i ≤ idx.card * (1-gap*lam/2) := by
  have pt : ∀ i ∈ idx, gap * (cost i - k*lam) ≤ 2*k*(1-H i) := by
    intro i hi
    by_cases e : k*lam ≤ cost i
    · nlinarith [mul_le_mul_of_nonneg_left (cap i hi) hg,
          mul_le_mul_of_nonneg_left (loss i hi e) hk.le,
          mul_nonneg hg (mul_nonneg hk.le hl)]
    · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hg (sub_nonpos.mpr (le_of_not_ge e)))
        (mul_nonneg (by linarith) (sub_nonneg.mpr (trivial i hi)))
  have hsum := sum_le_sum pt
  simp only [← mul_sum, sum_sub_distrib, sum_const, nsmul_eq_mul] at hsum
  apply le_of_mul_le_mul_left _ (show 0 < 2*k by linarith)
  linarith [mul_le_mul_of_nonneg_left total hg]

/-- Charge only the previously retained histories in the product. -/
theorem advance {I : Type*} (hist : Finset I) (w h : I → ℝ) (r b : ℝ)
    (hr : 0 ≤ r) (bound : ∑ i ∈ hist, w i ≤ b)
    (pos : ∀ i ∈ hist, 0 ≤ w i) (step : ∀ i ∈ hist, h i ≤ r) :
    ∑ i ∈ hist, w i * h i ≤ b*r := by
  refine le_trans (sum_le_sum (s:=hist) (fun i hi =>
    mul_le_mul_of_nonneg_left (step i hi) (pos i hi))) ?_
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right bound hr

#print axioms exposure
#print axioms advance
end PhaseSmoothing
