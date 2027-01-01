import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiltedContacts

/-- A gap on every outside word, after replacing h·u by x. -/
theorem outside (u x : ℝ) (hu : u ≤ 1/3) (hx : 0 ≤ x) :
    1/5 < 1 - 1.04*x + 0.46*(x^2-u*x) := by
  have h : u*x ≤ (1/3)*x := mul_le_mul_of_nonneg_right hu hx
  have h' : 0 ≤ (23*x-30)^2 := sq_nonneg _
  linarith

/-- One near-certain core label among three or more chosen labels. -/
theorem core (u h : ℝ) (hu : 0 < u) (hh : 2 ≤ h) :
    0 < (-0.004-0.005*h+0.46*h*(h-1))*u^2 := by
  apply mul_pos _ (pow_pos hu 2)
  have h' := mul_nonneg (show 0 ≤ h-2 by linarith) (show 0 ≤ h by linarith)
  linarith

/-- A singleton absence is an incident sum of pair absences. -/
theorem absent (r p : ℝ) :
    (3*r-1)*(1-p) - (r-p) + (r-1)*p = (2*r-1)*(1-p) := by ring

/-- Two layers in a fixed signed contrast of actual mask laws. -/
theorem strict (e : ℝ) (he : 0 < e) :
    1-((1+e)*1-e*0) < 0 := by linarith

/-- For any mask missing a mandatory triple, the second mask buys
coverage at s=1, even with every remaining label optional. -/
theorem compensator (r : ℝ) (hr : 0 < r) :
    (1/(r+1))*r ≤ 1-1/(r+1) := by
  have h := div_mul_cancel₀ (1 : ℝ) (show r+1 ≠ 0 by linarith)
  linarith

/-- Outside triple features already violate the separate demand bound. -/
theorem cap (r mass cost : ℝ)
    (hr : 3 ≤ r) (hm : 15/16 ≤ mass) (hc : cost ≤ 9/8) :
    cost < (r-1)*mass := by
  have h := mul_nonneg (show 0 ≤ r-3 by linarith) (show 0 ≤ mass by linarith)
  linarith

#print axioms outside
#print axioms core
#print axioms absent
#print axioms strict
#print axioms compensator
#print axioms cap
end TiltedContacts
