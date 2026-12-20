import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

namespace ParityReview
open Real Finset

/-- The tilted common table weights are w. The posterior p may have zeros.
f is the score less posterior log density and the log moment. -/
theorem dual {ι : Type*} (s : Finset ι) (p w f : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hw : ∀ i ∈ s, 0 < w i)
    (pn : ∑ i ∈ s, p i = 1) (wn : ∑ i ∈ s, w i = 1)
    (ratio : ∀ i ∈ s, 0 < p i → f i = log (w i / p i)) :
    ∑ i ∈ s, p i * f i ≤ 0 := by
  calc
    _ ≤ ∑ i ∈ s, (w i - p i) := by
      apply sum_le_sum
      intro i hi
      rcases (hp i hi).eq_or_lt with h | h
      · rw [← h, zero_mul, sub_zero]
        exact (hw i hi).le
      rw [ratio i hi h]
      have b := mul_le_mul_of_nonneg_left
        (log_le_sub_one_of_pos (div_pos (hw i hi) h)) h.le
      rwa [mul_sub, mul_div_cancel₀ _ h.ne', mul_one] at b
    _ = 0 := by rw [sum_sub_distrib, wn, pn, sub_self]

theorem pool (q h : ℝ) (prod : q*h = 1024) :
    h*(q/32-q/512) = 30 := by nlinarith

#print axioms dual
#print axioms pool
end ParityReview
