import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace BinarySeparation

/-- Linearizing the two response rows around the symmetric experiment. -/
theorem response (u m c D T : ℝ) (hm : 0 < m)
    (r : D = (1-m^2)*(T-u/2)) (t : T = D-c*m) :
    D = -(1-m^2)*(c*m+u/2)/m^2 := by
  rw [t] at r
  rw [eq_div_iff (pow_ne_zero _ hm.ne')]
  linarith

/-- Splitting the derivative at the critical value of the tilt. -/
theorem variation (u m c D : ℝ) (hm : 0 < m) (h : 0 < m-u*(1-m^2))
    (r : D = -(1-m^2)*(c*m+u/2)/m^2) :
    (u-m)*D+c*m^2 =
    ((m-u*(1-m^2))/m)*(c-u*(u-m)*(1-m^2)/(2*m*(m-u*(1-m^2)))) := by
  rw [r]
  field_simp
  ring

/-- Unconditional cancellation preserves a strict derivative on requests. -/
theorem request (low high a b : ℝ) (h : low+high=0) (hhi : 0 < high)
    (hab : a < b) : 0 < a*low+b*high := by
  nlinarith only [mul_pos (sub_pos.mpr hab) hhi,
    congrArg (fun x => a*x) h]

theorem exposed (F f A r t : ℝ) (ht : 0 < t) (forward : F ≤ f)
    (rev : A ≤ r) (dual : f+t*r ≤ F+t*A) :
    A = r ∧ F = f := by
  constructor
  · by_contra! h
    have hlt := lt_of_le_of_ne rev h
    linarith [mul_lt_mul_of_pos_left hlt ht]
  · linarith [mul_le_mul_of_nonneg_left rev ht.le]

#print axioms response
#print axioms variation
#print axioms request
#print axioms exposed
end BinarySeparation
