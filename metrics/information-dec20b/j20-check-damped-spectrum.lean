import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DampedCostCheck

theorem factorChange (s z w : ℂ) (hz : z+s ≠ 0) (hw : w+s ≠ 0) :
    (z-s)/(z+s) - (w-s)/(w+s) = 2*s*(z-w)/((z+s)*(w+s)) := by
  field_simp
  ring

/-- Bound the displacement relative to a unit-modulus center, where
u is the absolute center frequency, d the disk radius. -/
theorem displacement (s u d : ℝ) (hs : 0 ≤ s) (hu : 0 < u)
    (hd : d ≤ u^2/4) : 2*s*d/((3*u/4)*u) ≤ 2*s/3 := by
  apply (div_le_iff₀ (by positivity : 0 < 3*u/4*u)).mpr
  nlinarith [mul_le_mul_of_nonneg_left hd hs]

theorem order (k : ℕ) (hk : k ≤ 512) : 2*k+76 ≤ 1100 := by omega

#print axioms factorChange
#print axioms displacement
#print axioms order
end DampedCostCheck
