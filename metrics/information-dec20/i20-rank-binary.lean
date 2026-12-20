import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BinaryRuns

/-- In real coordinates on two complex amplitudes, the off-diagonal
part of the exit quadratic form is bounded by the diagonal part. -/
theorem phaseEffect (c u v x y s t : ℝ) (hc : 0 ≤ c)
    (h : u^2 + v^2 ≤ c^2) :
    0 ≤ c*(x^2+y^2+s^2+t^2)+2*(u*(x*s+y*t)+v*(x*t-y*s)) := by
  let D := x^2+y^2+s^2+t^2
  let Z := 2*(u*(x*s+y*t)+v*(x*t-y*s))
  have hD : 0 ≤ D := by unfold D; positivity
  have aux : (c*D)^2-Z^2 =
      (c^2-u^2-v^2)*D^2 + (u^2+v^2)*(x^2+y^2-s^2-t^2)^2 +
      4*(v*(x*s+y*t)-u*(x*t-y*s))^2 := by
    unfold D Z
    ring
  have hn : 0 ≤ c^2-u^2-v^2 := by linarith
  have hs : 0 ≤ (c*D)^2-Z^2 := by rw [aux]; positivity
  change 0 ≤ c*D+Z
  by_contra! bad
  have neg : 0 < c*D-Z := by linarith [mul_nonneg hc hD]
  nlinarith [mul_neg_of_neg_of_pos bad neg]

/-- The phase vector (1, s+i t) has squared norm two. -/
theorem phaseReadout (c u v s t : ℝ) (h : s^2+t^2=1) :
    (c*(1+s^2+t^2)+2*(u*s+v*t))/2 = c+u*s+v*t := by
  rw [add_assoc 1, h]
  ring

#print axioms phaseEffect
#print axioms phaseReadout
end BinaryRuns
