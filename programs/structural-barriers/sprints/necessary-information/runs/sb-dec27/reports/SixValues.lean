import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The scalar recurrence for the public message with six possible values. -/
namespace SixValues

theorem parameters :
    (((1/2 : ℝ) + 2*(21/50))/2 = 67/100) ∧
    (((1/2 : ℝ)^2 + 5*(1/10)^2 + 2*(21/50)^2 + 4*(1/25)^2)/2 =
      206/625) ∧
    ((6*(206/625 : ℝ) - 1)/5 = 611/3125) := by
  norm_num

theorem acceptance (p : ℕ → ℝ) (p0 : p 0 = 67/100)
    (step : ∀ d, p (d+1) = 611/3125 * p d + (1-611/3125)/4)
    (s : ℝ) (low : 255/256 ≤ s) (high : s ≤ 1) :
    2/3 < s * p 0 ∧ ∀ d : ℕ, s * p (d+1) < 1/3 := by
  have bounds (d : ℕ) : 0 ≤ p (d+1) ∧ p (d+1) ≤ 103787/312500 := by
    induction d with
    | zero =>
      rw [step, p0]
      norm_num
    | succ d ih =>
      rw [step (d+1)]
      constructor <;> linarith [ih.1, ih.2]
  constructor
  · rw [p0]
    linarith
  · intro d
    have h := mul_le_mul_of_nonneg_right high (bounds d).1
    linarith [(bounds d).2]

end SixValues
