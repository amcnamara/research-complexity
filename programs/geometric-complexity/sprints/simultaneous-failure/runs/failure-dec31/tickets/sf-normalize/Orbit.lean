import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ForwardPrices

/-- An orbit of reverse prices can be absorbed in the original orbit. -/
theorem absorb (a b w q η : ℝ) (reserve : b ≤ a + η * w)
    (switch : w ≤ q * a) (pos : 0 ≤ η) : b ≤ (1 + q * η) * a := by
  linarith [mul_le_mul_of_nonneg_left switch pos]

/-- Coercive bound at the chosen normalization, given the paid inequality. -/
theorem coercive (a b c K α : ℝ) (paid : b ≤ (1 + α) * a) :
    (K/c - α) * a ≤ (1 + K/c) * a - b := by
  linarith

/-- The threshold on mean error in cut coordinates. -/
theorem error (a b c K loss α : ℝ)
    (upper : a ≤ c + 1) (lower : c + K - loss ≤ b)
    (paid : b ≤ (1 + α) * a) (pos : 0 ≤ α) :
    K - 1 - α * (c + 1) ≤ loss := by
  linarith [mul_le_mul_of_nonneg_left upper pos]

/-- Here a and b are the two support averages on the positive body.
The test remains unchanged through positive padding of any depth. -/
theorem invariant (a b t : ℝ) (ha : 0 < a) (ht : 0 ≤ t) :
    ((1 + t) * b - (1 + t) * a) / ((1 + t) * a) = (b - a) / a := by
  have ht' : 0 < 1 + t := by linarith
  rw [div_eq_div_iff (mul_pos ht' ha).ne' ha.ne']
  ring

#print axioms absorb
#print axioms coercive
#print axioms error
#print axioms invariant
end ForwardPrices
