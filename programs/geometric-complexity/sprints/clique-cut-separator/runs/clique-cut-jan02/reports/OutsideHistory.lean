import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace OutsideHistory

/-- Clearing the probability denominator for a miss event. The inside
branch has a available labels and the outside branches have c labels.
The tested set contains i and j labels from these parts. -/
theorem miss (a c i j z : ℝ) (ha : 0 < a) :
    a * (z * ((a-i)/a)) + (c-j)*z = (a+c-(i+j))*z := by
  field_simp
  ring

/-- When the test asks to miss more inside labels than are available,
the event already has probability zero. -/
theorem impossible (a c i j z : ℝ) (hz : z = 0) :
    a*0 + (c-j)*z = (a+c-(i+j))*z := by
  rw [hz]
  ring

/-- A common affine dependence works for any original miss probability. -/
theorem reduce (p m d t x : ℝ) (hd : d = 0) :
    (m-t*d)*p + x = m*p + x := by
  rw [hd]
  ring

/-- A fixed transition mass leaves a lower singleton bound unchanged
when the old occurrence is retained. -/
theorem floorAfter (mass hit gain prob b : ℝ)
    (hm : mass ≤ b*hit) (hg : 0 ≤ gain) (hp : 0 ≤ prob) (hb : 0 ≤ b) :
    mass*prob ≤ b*(hit*prob + gain) := by
  have a := mul_le_mul_of_nonneg_right hm hp
  have g := mul_nonneg hb hg
  linarith

#print axioms miss
#print axioms impossible
#print axioms reduce
#print axioms floorAfter
end OutsideHistory
