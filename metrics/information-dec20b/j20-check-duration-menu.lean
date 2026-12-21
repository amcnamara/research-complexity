import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DurationReview

/-- One off-band node of the adaptive tree. The hypothesis hv is the
single observation TV bound tested on the alternative continuation value. -/
theorem offBand {ι : Type*} (s : Finset ι) (p q f g h : ι → ℝ) (e r : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hm : ∑ i ∈ s, p i = 1)
    (hv : (∑ i ∈ s, q i * g i) - (∑ i ∈ s, p i * g i) ≤ e)
    (ih : ∀ i ∈ s, g i - f i ≤ h i + r) :
    (∑ i ∈ s, q i * g i) - (∑ i ∈ s, p i * f i) ≤
      (∑ i ∈ s, p i * h i) + r + e := by
  have hchild := Finset.sum_le_sum (s := s)
    (fun i hi => mul_le_mul_of_nonneg_left (ih i hi) (hp i hi))
  simp only [mul_sub, mul_add, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.sum_mul, hm, one_mul] at hchild
  linarith

/-- When the density perturbation dominates quantile error, a fixed point
of the normalized negative moment map is impossible. -/
theorem boundary (integral empirical error c sq : ℝ) (hs : 0 < sq)
    (hc : 0 < c) (hi : error < integral) (he : integral - empirical ≤ error)
    (hf : empirical = -(c * sq)) : False := by
  linarith [mul_pos hc hs]

#print axioms offBand
#print axioms boundary
end DurationReview
