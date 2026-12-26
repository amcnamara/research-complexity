import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OneScalarSign

/-- On a positive word t is the absolute normalized amplitude and k
    is the probability that the predictor gets its sign wrong. -/
theorem signCost (t k : ℝ) (ht : 0 ≤ t) (hk : 0 ≤ k) (h : k ≤ 1) :
    min 1 (t^2) - 2*k - max 0 (t^2-1) ≤ t*(1-2*k) := by
  rcases le_total t 1 with ht' | ht'
  · have hb := mul_nonneg hk (sub_nonneg.mpr ht')
    nlinarith [min_le_right (1 : ℝ) (t^2), le_max_left (0 : ℝ) (t^2-1)]
  · have hb := mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr ht')
    nlinarith [min_le_left (1 : ℝ) (t^2), le_max_right (0 : ℝ) (t^2-1)]

theorem errorBudget (delta err bias c rem : ℝ)
    (ha : 1 - 2*delta - 2*err - rem ≤ bias)
    (hb : bias ≤ c + rem) :
    (1 - c)/2 - delta - rem ≤ err := by
  linarith

/-- Extract one table with plus second moment at most ten.
    The discarded mass has been charged once. -/
theorem gap (a b c t : ℝ) (h₁ : 0.99 - t ≤ a)
    (h₂ : b ≤ 0.587 + t) (h₃ : c ≤ 0.1 + t) :
    0.303 - 3*t ≤ a - b - c := by
  linarith

#print axioms signCost
#print axioms errorBudget
#print axioms gap
end OneScalarSign
