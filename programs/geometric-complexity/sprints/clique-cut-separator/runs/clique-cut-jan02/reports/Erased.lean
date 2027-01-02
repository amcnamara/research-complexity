import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Erased

/-- Absorb the missing part of the full mean absolute error. -/
theorem absorb (t rho full kept reserve : ℝ)
    (ht : 0 ≤ t) (h : 0 < 1 - rho*t)
    (miss : full ≤ kept + rho * (t*full))
    (test : t*kept ≤ (1-rho*t)*reserve) :
    t*full ≤ reserve := by
  apply le_of_mul_le_mul_left _ h
  nlinarith [mul_le_mul_of_nonneg_left miss ht]

/-- Squared residual lower bound on the retained second moment. -/
theorem retained (a lost total t rho : ℝ)
    (h : lost ≤ rho*(t*total)) (eq : a = total-lost) :
    (1-rho*t)*total ≤ a := by
  nlinarith

/-- Convert a Euclidean projection bound into the paid reserve. -/
theorem radius (b err beta loss t reserve dot : ℝ)
    (hb : 0 < beta) (he : 0 ≤ err) (ht : 0 ≤ t) (hr : 0 ≤ reserve)
    (hx : b ≤ (6/5:ℝ)^2*t) (hy : beta*err ≤ loss)
    (cs : dot^2 ≤ b*err)
    (test : (6/5:ℝ)^2*t*loss ≤ beta*reserve^2) :
    dot ≤ reserve := by
  have h₁ : dot^2 ≤ (6/5:ℝ)^2*t*err :=
    le_trans cs (mul_le_mul_of_nonneg_right hx he)
  have h₂ : beta * dot^2 ≤ beta * reserve^2 := by
    calc
      _ ≤ beta * ((6/5:ℝ)^2*t*err) := mul_le_mul_of_nonneg_left h₁ hb.le
      _ = (6/5:ℝ)^2*t*(beta*err) := by ring
      _ ≤ (6/5:ℝ)^2*t*loss := mul_le_mul_of_nonneg_left hy (by nlinarith)
      _ ≤ _ := test
  have h₃ := le_of_mul_le_mul_left h₂ hb
  nlinarith

theorem shift (payment dist target proposed : ℝ) (hp : 0 ≤ payment)
    (e : payment - dist + proposed ≤ proposed - target) :
    target ≤ dist := by linarith

end Erased

#print axioms Erased.absorb
#print axioms Erased.retained
#print axioms Erased.radius
#print axioms Erased.shift
