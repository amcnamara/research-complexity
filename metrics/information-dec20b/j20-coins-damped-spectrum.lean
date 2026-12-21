import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace DampedSpectrum

/-- The imbalance expression recovers the specified initial data. -/
theorem initial (r : ℝ) (hr : 1-2*r ≠ 0) :
    ((1-r)*1-r*1)/(1-2*r) = 1 ∧
    ((1-r)*(-r)-r*(-(1-r)))/(1-2*r) = 0 := by
  constructor <;> field_simp <;> ring

/-- Slow and fast exponentials solve the same equation. -/
theorem imbalance (r a u v : ℝ) (h : 4*a = r*(1-r)) :
    ((1-r)*r^2*u-r*(1-r)^2*v) + ((1-r)*(-r)*u+r*(1-r)*v)
       + 4*a*((1-r)*u-r*v) = 0 := by
  rw [h]
  ring

/-- The squared imaginary-axis norm of each zero factor is one. -/
theorem isometry (w s : ℝ) (hs : 0 < s) :
    ((w^2-s^2)/(w^2+s^2))^2 + ((2*s*w)/(w^2+s^2))^2 = 1 := by
  have h : w^2+s^2 ≠ 0 := by nlinarith [sq_nonneg w, sq_pos_of_pos hs]
  field_simp
  ring

/-- After one normalized innovation, the remaining squared shift loses exactly
    its squared scalar component, here in finite coordinates. -/
theorem innovation (u v a b : ℝ) (h : a^2+b^2=1) :
    (u-(u*a+v*b)*a)^2+(v-(u*a+v*b)*b)^2+(u*a+v*b)^2 = u^2+v^2 := by
  have e := congrArg (fun z : ℝ => (u*a+v*b)^2*z) h
  dsimp at e
  linarith

#print axioms initial
#print axioms imbalance
#print axioms isometry
#print axioms innovation
end DampedSpectrum
