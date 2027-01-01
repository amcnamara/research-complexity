import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace CenteredTangent

/-- On clearing the contact denominator every residual coordinate
    is integral and strictly below one in magnitude. -/
theorem atContact (a c r : ℝ) (ha : 0 ≤ a) (hc : a < c)
    (small : c*|r| ≤ a) (gap : r = 0 ∨ 1 ≤ |r|) : r = 0 := by
  rcases gap with h | h
  · exact h
  · have h' := mul_le_mul_of_nonneg_left h (le_trans ha hc.le)
    linarith

/-- The common first denominator and the neighborhood radius factor out. -/
theorem nextInput (x u a b t q v : ℝ) (hu : u ≠ 0) (atCenter : q*x = u*v) :
    q*(x+t*a) - (u+t*b)*v = t*q*(a-b*x/u) := by
  field_simp
  linear_combination (u+t*b) * atCenter

/-- Two unchanged entries with different baseline values suffice to
    read the coefficient of a moving data slot. -/
theorem coordinates (p q x t s z yp yq yx : ℝ) (diff : p ≠ q)
    (hp : yp = t+s*p) (hq : yq = t+s*q) (hx : yx = z+t+s*x) :
    yx-yq-(yp-yq)/(p-q)*(x-q) = z := by
  have ne := sub_ne_zero.mpr diff
  rw [hp, hq, hx]
  field_simp
  ring

theorem exponents (D h : ℤ) :
    h*(h-1) + 2*h*(D-h) = 2*h*D-h*(h+1) := by ring

#print axioms atContact
#print axioms nextInput
#print axioms coordinates
#print axioms exponents
end CenteredTangent
