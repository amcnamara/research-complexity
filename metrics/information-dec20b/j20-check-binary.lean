import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace BinaryWireCheck

/-- The change in receiver price separates into selected conditional
    information and information already visible from the first record. -/
theorem cost (r r0 conditional beta sites total uncond loss scale : ℝ)
    (hbeta : 0 < beta) (hn : 0 < sites)
    (rev : total ≤ sites * beta * r + loss)
    (split : sites * beta * conditional - loss + uncond ≤ total)
    (carried : sites * beta * r0 * scale - loss ≤ uncond) :
    conditional + r0 * scale ≤ r + 3 * loss / (sites * beta) := by
  have h := mul_pos hn hbeta
  rw [add_comm r, ← sub_le_iff_le_add, le_div_iff₀ h]
  linarith

/-- Collision with a wrong label after conditioning on a fixed public
    partition of the alphabet and integrating out the first clock. -/
theorem collision (extra : ℝ) (h : 0 ≤ extra) :
    1 - 1 / (1 + extra) ≤ extra := by
  have hp : 0 < 1 + extra := by linarith
  rw [sub_le_comm, le_div_iff₀ hp]
  nlinarith [sq_nonneg extra]

/-- Revelation buys half its slack even with errors in both prices. -/
theorem grid (f gap t eps h w a b : ℝ) (hg : 0 ≤ gap) (hw : 0 ≤ w) (hw' : w ≤ 1)
    (ha : a ≤ t + eps) (hb : b ≤ f + w*gap/2) (ht : 0 ≤ t + eps) :
    (1-w)*a + w*h ≤ t + eps + w*h ∧
    (1-w)*b + w*(f-gap) ≤ f - w*gap/2 := by
  constructor
  · linarith [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hw'),
      mul_nonneg hw ht]
  · have hh := mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr hw')
    linarith [mul_nonneg (sq_nonneg w) hg]

#print axioms cost
#print axioms collision
#print axioms grid
end BinaryWireCheck
