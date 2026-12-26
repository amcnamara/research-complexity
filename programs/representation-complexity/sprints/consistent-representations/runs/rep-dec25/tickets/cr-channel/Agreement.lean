import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/- Finite steps in the loss transfer of agreement.md.
Weights can include the shared output randomness. -/
namespace ChannelAgreement
open Finset
variable {I Ω : Type*} [Fintype I] [Fintype Ω]

/-- On fitting partitions the centered collision count is at least t/4.
Given the variance bound this controls their total probability. -/
theorem collision (a x hit : I → ℝ) (t k : ℝ) (ht : 0 < t) (hk : 0 < k)
    (ha : ∀ i, 0 ≤ a i) (hh : ∀ i, hit i = 0 ∨ hit i = 1)
    (gap : ∀ i, hit i = 1 → t / 4 ≤ x i)
    (variance : ∑ i, a i * (x i)^2 ≤ t^2 / (2*k)) :
    ∑ i, a i * hit i ≤ 8 / k := by
  have step : (∑ i, a i * hit i) * (t/4)^2 ≤ ∑ i, a i * (x i)^2 := by
    rw [sum_mul]
    apply sum_le_sum
    intro i _
    rw [mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (ha i)
    rcases hh i with h|h
    · simp only [h, zero_mul, sq_nonneg]
    · rw [h, one_mul]
      exact pow_le_pow_left₀ (by positivity) (gap i h) 2
  apply le_of_mul_le_mul_right _ (show 0 < (t/4)^2 by positivity)
  refine step.trans (variance.trans_eq ?_)
  field_simp
  ring

/-- Couple the same list to both hypotheses. If the alternative scores
at least as well, the true failure is at least half their incompatibility. -/
theorem compare (a f g : I → ℝ) (η : ℝ)
    (ha : ∀ i, 0 ≤ a i) (norm : ∑ i, a i = 1)
    (hf : ∀ i, f i ≤ 1) (hg : ∀ i, g i ≤ 1)
    (beats : ∑ i, a i * f i ≤ ∑ i, a i * g i)
    (common : ∑ i, a i * (f i * g i) ≤ η) :
    1 - η ≤ 2 * (1 - ∑ i, a i * f i) := by
  have joint : ∑ i, (a i * f i + a i * g i) ≤
      ∑ i, (a i + a i * (f i * g i)) := by
    apply sum_le_sum
    intro i _
    rw [← mul_add, ← mul_one_add]
    apply mul_le_mul_of_nonneg_left _ (ha i)
    nlinarith [mul_nonneg (sub_nonneg.mpr (hf i)) (sub_nonneg.mpr (hg i))]
  rw [sum_add_distrib, sum_add_distrib, norm] at joint
  linarith

/-- Integrate the pointwise comparison over a fixed observation law. -/
theorem transfer (w fail far : Ω → ℝ) (η δ : ℝ)
    (hw : ∀ z, 0 ≤ w z) (hη : η < 1)
    (cost : ∑ z, w z * fail z ≤ δ)
    (point : ∀ z, far z * (1 - η) ≤ 2 * fail z) :
    ∑ z, w z * far z ≤ 2 * δ / (1 - η) := by
  apply (le_div_iff₀ (by linarith : 0 < 1 - η)).mpr
  apply le_trans _ (mul_le_mul_of_nonneg_left cost (by norm_num : (0:ℝ) ≤ 2))
  rw [sum_mul, mul_sum]
  apply sum_le_sum
  intro z _
  nlinarith only [mul_le_mul_of_nonneg_left (point z) (hw z)]

#print axioms collision
#print axioms compare
#print axioms transfer
end ChannelAgreement
