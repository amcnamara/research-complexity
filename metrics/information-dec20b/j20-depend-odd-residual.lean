import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ResidualEdge

/-- Two normalized transitions. r is the common odds multiplier and
s is the context-dependent correction. Probability ratio p1/p0 = r*s. -/
theorem balance (r s p0 p1 : ℝ) (hr : 0 < r) (hs : 0 < s)
    (law : p1 = r * s * p0) :
    1/(1+s) * p1 * (1/(1+r)) =
      s/(1+s) * p0 * (r/(1+r)) := by
  have hr1 : 0 < 1+r := by linarith
  have hs1 : 0 < 1+s := by linarith
  rw [law]
  field_simp
  ring

/-- A positive forward or reverse transition forces both averaged
weights to be positive via the reference context. -/
theorem positive (a b u v floor : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hp : 0 < floor)
    (hu : 0 < u) (hv : 0 < v) (mass : floor ≤ a+b)
    (reference : u * a = v * b) :
    0 < a ∧ 0 < b := by
  constructor
  · by_contra h
    have a0 : a = 0 := le_antisymm (le_of_not_gt h) ha
    rw [a0, mul_zero] at reference
    linarith [mul_pos hv (show 0 < b by linarith)]
  · by_contra h
    have b0 : b = 0 := le_antisymm (le_of_not_gt h) hb
    rw [b0, mul_zero] at reference
    linarith [mul_pos hu (show 0 < a by linarith)]

/-- A limit of the logistic context weights cannot be at the boundary. -/
theorem interior (x a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (law : x*a = (1-x)*b) :
    0 < x ∧ x < 1 := by
  have t : 0 < a+b := add_pos ha hb
  constructor
  · apply pos_of_mul_pos_left _ t.le
    nlinarith
  · apply lt_of_mul_lt_mul_right _ t.le
    nlinarith

#print axioms balance
#print axioms positive
#print axioms interior
end ResidualEdge
