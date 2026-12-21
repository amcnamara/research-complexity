import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EmitterOrder

/-- A slot touching a side is either intact there or split. -/
theorem slots (m s left right split : ℕ) (hs : 0 < s) (few : split < m)
    (hl : 4*m*s ≤ (left + split)*s)
    (hr : 4*m*s ≤ (right + split)*s) :
    3*m ≤ left ∧ 3*m ≤ right := by
  have h := Nat.le_of_mul_le_mul_right hl hs
  have k := Nat.le_of_mul_le_mul_right hr hs
  constructor <;> omega

/-- Count unordered pairs on opposite sides, including the one-in-three mode. -/
theorem good (m left right : ℕ) (hl : 3*m ≤ left) (hr : 3*m ≤ right) :
    3*(8*m*(8*m-1)) ≤ 24*(left*right) := by
  have h := Nat.mul_le_mul hl hr
  have g := Nat.mul_le_mul_left (8*m) (Nat.sub_le (8*m) 1)
  nlinarith

/-- A greedy round charges all intervals containing its last position. -/
theorem round (m taken remaining removed : ℕ)
    (cap : removed ≤ m) (tail : remaining ≤ m*taken) :
    remaining + removed ≤ m*(taken+1) := by
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.add_le_add tail cap

/-- Price one extra matching selector in the squared-affinity estimate. -/
theorem matching (x : ℝ) : (x+x+x/2)/3 = x*(5/6) := by
  ring

/-- Actual suffix average x, conditional squared loss t, event probability p. -/
theorem selection (x t p : ℝ) (hx : 0 ≤ x) (ht : 0 ≤ t)
    (hp : 1/12 ≤ p) :
    (1-p)*x + p*((1-t)*x) ≤ (1-t/12)*x := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (mul_nonneg ht hx)]

#print axioms slots
#print axioms good
#print axioms round
#print axioms matching
#print axioms selection
end EmitterOrder
