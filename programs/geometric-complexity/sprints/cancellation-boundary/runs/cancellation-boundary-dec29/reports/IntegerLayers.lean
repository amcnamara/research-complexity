import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two scalar ingredients of the box restriction argument.
   All comparison weights, biases and slack factors are real. -/
namespace IntegerLayers

/-- Three small values with unit or larger gaps bound the leading coefficient.
    The first sample has been translated to zero. -/
theorem spread (a b c d e h : ℝ) (hd : 1 ≤ d) (he : 1 ≤ e)
    (h₀ : |c| ≤ h) (h₁ : |a * d^2 + b * d + c| ≤ h)
    (h₂ : |a * (d + e)^2 + b * (d + e) + c| ≤ h) :
    |a| ≤ 2 * h := by
  have d0 : 0 ≤ d := by linarith
  have e0 : 0 ≤ e := by linarith
  have pos : 0 < d + e := by linarith
  have id : a * (d * e) * (d + e) =
      e * c - (d + e) * (a * d^2 + b * d + c) +
      d * (a * (d + e)^2 + b * (d + e) + c) := by ring
  have bound : |a| * (d * e) * (d + e) ≤ (2 * h) * (d + e) := by
    have rew : |a| * (d * e) * (d + e) = |a * (d * e) * (d + e)| := by
      rw [abs_mul, abs_mul, abs_of_nonneg (mul_nonneg d0 e0), abs_of_pos pos]
    rw [rew, id]
    refine (abs_add_le _ _).trans ?_
    refine (add_le_add (abs_sub _ _) le_rfl).trans ?_
    rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg e0, abs_of_nonneg d0, abs_of_pos pos]
    linarith only [mul_le_mul_of_nonneg_left h₀ e0, mul_le_mul_of_nonneg_left h₁ pos.le,
      mul_le_mul_of_nonneg_left h₂ d0]
  have hde : 1 ≤ d * e := by nlinarith
  have hmul : |a| * (d * e) ≤ 2 * h := by
    by_contra! hlt
    exact (not_lt_of_ge bound) (mul_lt_mul_of_pos_right hlt pos)
  exact (le_mul_of_one_le_right (abs_nonneg a) hde).trans hmul

/-- Two large products in a rank-one summand cannot cross at a small entry. -/
theorem cross (x y u v M δ t : ℝ)
    (hx : 0 ≤ x * v) (hy : 0 ≤ u * y) (ht : 0 ≤ t)
    (h₁ : t ≤ x * y) (h₂ : t ≤ u * v)
    (h₃ : u * y ≤ M) (gap : δ * M < t * t) :
    δ < x * v := by
  by_contra! he
  have lo := mul_le_mul h₁ h₂ ht (ht.trans h₁)
  have hi := mul_le_mul he h₃ hy (hx.trans he)
  nlinarith only [lo, hi, gap]

#print axioms spread
#print axioms cross

end IntegerLayers
