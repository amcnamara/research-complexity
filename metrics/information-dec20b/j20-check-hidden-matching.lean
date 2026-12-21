import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RoundReview

/-- When one stream changes, the drift of the squared sum equals
the drift of its squared likelihood. Both increments are predictable
multiples of the same fair sign. -/
theorem mixtureDrift (total active change : ℝ) :
    ((total + change)^2 + (total - change)^2)/2 - total^2 =
    ((active + change)^2 + (active - change)^2)/2 - active^2 := by
  ring

/-- The common factor on the threshold induction uses one power
of the squared reversed scale and geometric growth only. -/
theorem reverseScale (L x u : ℝ) (hL : 16 ≤ L) (hx : 0 ≤ x)
    (hu : x * L ≤ u) : 2*x^2*L ≤ u^2/8 := by
  have hxL : 0 ≤ x * L := mul_nonneg hx (by linarith)
  have hbound := mul_nonneg (sub_nonneg.mpr hu)
    (show 0 ≤ u + x * L by linarith)
  have hfirst := mul_nonneg (sq_nonneg x)
    (show 0 ≤ L^2 - 16*L by nlinarith)
  nlinarith

theorem geometricLoss (j : ℕ) :
    (1 / (16 * 2^(j+1)) : ℝ) =
    1 / (16 * 2^j) - 1 / (16 * 2^(j+1)) := by
  rw [pow_succ]
  field_simp
  ring

#print axioms mixtureDrift
#print axioms reverseScale
#print axioms geometricLoss
end RoundReview
