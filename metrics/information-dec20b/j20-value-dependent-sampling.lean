import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace DependentSampling

theorem parityPosterior (a : ℝ) : (1+a)/((1+a)+(1-a)) = (1+a)/2 := by
  rw [show (1+a)+(1-a) = 2 by ring]

theorem margin (success failure bias : ℝ)
    (hb : bias ≤ 1/16) (hf : failure ≤ 1/32)
    (hu : success ≤ (1+bias)/2 + failure) : 1/8 < 1-success := by linarith

theorem separation (distance loss : ℝ)
    (hd : 1/3 ≤ distance) (hl : loss ≤ 1/100) :
    1/4 < (9/10)*(distance-loss) := by linarith

/-- A uniform replacement scales every mean-zero component by 1-p. -/
theorem cancel (x base p : ℝ) (hp : p < 1) :
    ((1-p)*x+p*base-p*base)/(1-p) = x := by
  have hn : 1-p ≠ 0 := by linarith
  field_simp

#print axioms parityPosterior
#print axioms margin
#print axioms separation
#print axioms cancel

end DependentSampling
