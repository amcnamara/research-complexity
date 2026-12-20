import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AdviceCheck

theorem loss (x : ℝ) (hx : x^2 ≤ 1) :
    -Real.log (1-9/16*x^2)/2 ≤ 9/14*x^2 := by
  have hp : 0 < 1-9/16*x^2 := by linarith
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at h
  have h1 : (1-9/16*x^2)⁻¹ - 1 = (9/16*x^2)/(1-9/16*x^2) := by
    rw [eq_div_iff hp.ne', sub_mul, inv_mul_cancel₀ hp.ne']
    ring
  rw [h1] at h
  have h2 : 9/16*x^2/(1-9/16*x^2) ≤ 9/7*x^2 := by
    rw [div_le_iff₀ hp]
    nlinarith only [mul_le_mul_of_nonneg_right hx (sq_nonneg x)]
  linarith

theorem testing (p q r : ℝ) (hp : 2/3 ≤ p) (hq : q ≤ 1/3) :
    1/18 ≤ (p-r)^2+(q-r)^2 := by
  have h : 1/3 ≤ p-q := by linarith
  have k : 1/9 ≤ (p-q)^2 := by nlinarith
  nlinarith only [k, sq_nonneg (p+q-2*r)]

theorem reserve (x y u v : ℝ) :
    (x*u + (-y)*(-v) + (-x)*(-u) + y*v)/4 = (x*u + y*v)/2 := by ring

#print axioms loss
#print axioms testing
#print axioms reserve
end AdviceCheck
