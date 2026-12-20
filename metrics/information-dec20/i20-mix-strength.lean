import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

open Finset
namespace StrengthMix

/-- In a good section, s is upper triangular Frobenius norm, z is the
square root of total unordered pair information, and u is its double
divided by the number m of remaining blocks. -/
theorem price {m s a h z u : ℝ}
    (hm : 0 < m) (hs : 0 ≤ s) (ha : 0 ≤ a) (hh : 0 < h)
    (hz : 0 ≤ z) (hu : 0 ≤ u)
    (cap : s ≤ 2 * m * a)
    (gain : h * (m + s) ≤ 4 * s * z)
    (avg : 2 * z^2 = m * u) :
    h^2 / (32 * (1 + m * (min a 1)^2)) ≤ u := by
  let b := min a 1
  have hb : 0 ≤ b := le_min ha zero_le_one
  have upper : s ≤ 2 * (m + s) * b := by
    dsimp [b]
    rcases le_total a 1 with ha1 | ha1
    · rw [min_eq_left ha1]
      nlinarith [mul_nonneg hs ha]
    · rw [min_eq_right ha1]
      linarith
  have hl : h ≤ 8 * b * z := by
    apply le_of_mul_le_mul_right _ (show 0 < m + s by positivity)
    nlinarith only [gain, mul_le_mul_of_nonneg_right upper hz]
  have he : (8 * b * z)^2 = 32 * (m * b^2) * u := by
    linear_combination 32 * b^2 * avg
  apply (div_le_iff₀ (by positivity)).mpr
  change h ^ 2 ≤ u * (32 * (1 + m * b ^ 2))
  nlinarith only [hu, he, pow_le_pow_left₀ hh.le hl 2]

/-- Expected potential B, expected chosen marginal divergence d, expected
sum u of mutual informations, indexed in order of exposure. -/
theorem budget (n : ℕ) (B d u : ℕ → ℝ)
    (initial : 0 ≤ B 0) (final : B n = 0)
    (step : ∀ i < n, B (i+1) = B i - d i + u i) :
    ∑ i ∈ range n, u i ≤ ∑ i ∈ range n, d i := by
  have telescope : ∑ i ∈ range n, (u i - d i) = B n - B 0 := by
    rw [← sum_range_sub B]
    refine sum_congr rfl fun i hi => ?_
    rw [step i (mem_range.mp hi)]
    ring
  rw [sum_sub_distrib, final] at telescope
  linarith

#print axioms price
#print axioms budget
end StrengthMix
