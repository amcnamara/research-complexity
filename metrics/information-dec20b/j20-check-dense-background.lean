import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace BackgroundCheck
open Real

/-- Test a Bernoulli law by multiplying the survivor weight by 1/2. -/
theorem tilt (p : ℝ) (hp : p ≤ 1) :
    p / 2 ≤ -log (1 - p/2) := by
  linarith [log_le_sub_one_of_pos (show 0 < 1 - p/2 by linarith)]

/-- Total divergence D pays twice for the incident projections. -/
theorem tailCost (D H m : ℝ) (hm : 0 ≤ m) (h : m ≤ H/2)
    (hd : H/2 - log 2 * m ≤ 2*D) : H/16 ≤ D := by
  have l : log 2 ≤ 3/4 := by linarith [log_two_lt_d9]
  linarith [mul_le_mul_of_nonneg_right l hm]

/-- The blank symbols in binary mark entropy cost at most the mark probability. -/
theorem blank (t : ℝ) (h : t < 1) : -(1-t)*log (1-t) ≤ t := by
  have hp : 0 < 1-t := sub_pos.mpr h
  have z := log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [log_inv] at z
  have hz := mul_le_mul_of_nonneg_left z hp.le
  rw [mul_sub, mul_inv_cancel₀ hp.ne', mul_one] at hz
  linarith

/-- For fixed x,y the two z choices have opposite cubic signs. -/
theorem marginal (a b c : ℝ) (ha : a = 1 ∨ a = -1) :
    exp (c + b * a) + exp (c - b * a) = exp c * (exp b + exp (-b)) := by
  rcases ha with h | h <;> rw [h, sub_eq_add_neg, exp_add, exp_add]
  · simp [mul_add]
  · simp [mul_add, add_comm]

#print axioms tilt
#print axioms tailCost
#print axioms blank
#print axioms marginal
end BackgroundCheck
