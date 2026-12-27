import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar implications for the conditional probability calculation in decoder.md. -/
namespace VolumeRelations

/-- Removing a minimal relation gives C ≤ Z (1 + C). Clamp the error at one. -/
theorem clamp {C Z e : ℚ} (hC : 0 ≤ C)
    (h : C ≤ Z * (1 + C)) (cap : e ≤ 1) (bound : e ≤ C) : e ≤ 2 * Z := by
  by_cases hz : 2 * Z ≥ 1
  · exact cap.trans hz
  have aux := mul_le_mul_of_nonneg_right (le_of_not_ge hz) hC
  nlinarith

/-- The normalized odd terms come from an odd minimal relation plus
an even remainder. Positive even terms can pay for all such remainders. -/
theorem odd {prob base even neg oddMin : ℚ} (hp : 0 ≤ prob) (hb : 0 ≤ base)
    (he : 0 ≤ even) (hq : prob = base * (1 + even - neg))
    (split : neg ≤ oddMin * (1 + even)) :
    base * (1 - oddMin) ≤ prob := by
  by_cases hz : 1 ≤ oddMin
  · exact (mul_nonpos_of_nonneg_of_nonpos hb (by linarith)).trans hp
  rw [hq]
  apply mul_le_mul_of_nonneg_left _ hb
  have aux := mul_nonneg (show 0 ≤ 1 - oddMin by linarith) he
  nlinarith

/-- One stage of telescoping, with a residual product multiplying the stage loss. -/
theorem step {value next base rest final loss tail : ℚ}
    (hr : 0 ≤ rest)
    (h : base * value - loss ≤ next)
    (ht : rest * next - tail ≤ final) :
    (rest * base) * value - (rest * loss + tail) ≤ final := by
  have h' := mul_le_mul_of_nonneg_left h hr
  linarith only [h', ht]

#print axioms clamp
#print axioms odd
#print axioms step
end VolumeRelations
