import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace OddReview
open Finset

/-- A positive marginal event survives a fixed prescribed replica pattern.
The bad-start mass a and comparison factor L work simultaneously for all
letters. The environmental weights are w. -/
theorem sameSign {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (w p a : ι → ℝ) (z : ι → κ → ℝ) (L c : ℝ)
    (hL : 0 < L) (hc : 0 ≤ c)
    (hw : ∀ i ∈ s, 0 ≤ w i) (total : ∑ i ∈ s, w i = 1)
    (hp : ∀ i ∈ s, p i ≤ 1) (ha : ∀ i ∈ s, 0 ≤ a i)
    (hz : ∀ i ∈ s, ∀ j ∈ t, 0 ≤ z i j)
    (transfer : ∀ i ∈ s, ∀ j ∈ t, p i ≤ a i + L * z i j) :
    c^t.card * ((∑ i ∈ s, w i*p i) - (∑ i ∈ s, w i*a i) - L*c) ≤
      ∑ i ∈ s, w i * ∏ j ∈ t, z i j := by
  have point (i : ι) (hi : i ∈ s) :
      c^t.card * (p i - a i - L*c) ≤ ∏ j ∈ t, z i j := by
    by_cases h : p i ≤ a i + L*c
    · exact (mul_nonpos_of_nonneg_of_nonpos (pow_nonneg hc _) (by linarith)).trans
        (prod_nonneg (hz i hi))
    have step : ∀ j ∈ t, c ≤ z i j := by
      intro j hj
      apply le_of_mul_le_mul_left _ hL
      linarith [transfer i hi j hj]
    apply le_trans (mul_le_of_le_one_right (pow_nonneg hc _) (by
      linarith [hp i hi, ha i hi, mul_nonneg hL.le hc]))
    simpa using prod_le_prod (fun _ _ => hc) step
  have bound := sum_le_sum (s := s)
    (fun i hi => mul_le_mul_of_nonneg_left (point i hi) (hw i hi))
  have reshape : ∀ i, w i * (c^t.card * (p i - a i - L*c)) =
      c^t.card * (w i*p i - w i*a i - w i*(L*c)) := by
    intro i
    rw [mul_left_comm, mul_sub (w i), mul_sub (w i)]
  simp_rw [reshape, ← mul_sum, sum_sub_distrib, ← sum_mul, total, one_mul] at bound
  exact bound

/-- A change of mass in the capped height transport. -/
theorem clipped (r y B M : ℝ) (hr : 0 < r) (hm : 0 ≤ M) (cut : 1 ≤ r*B) :
    min (r*y) M ≤ r * min y (M*B) := by
  rw [mul_min_of_nonneg _ _ hr.le]
  exact min_le_min_left _ (by nlinarith [mul_le_mul_of_nonneg_left cut hm])

#print axioms sameSign
#print axioms clipped
end OddReview
