import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SingleSiteClock

/-- g is the unchanged auxiliary coordinate. The two sides are
    exponents of the rotation applied to the same input string. -/
theorem stationary {G : Type*} [AddCommGroup G] (g i j : G) :
    -(g-i)+(j-i) = -(g-j) := by abel

theorem marked {G : Type*} [AddCommGroup G] (g i j : G) :
    (g-j)+(j-i) = g-i := by abel

/-- r and s denote the two directed entries. Recover the first one
    by separate Pauli X and Y expectation tests. -/
theorem unit (r s : ℂ) :
    ((r+s) + Complex.I*((-Complex.I)*r+Complex.I*s))/2 = r := by
  rw [show Complex.I*((-Complex.I)*r+Complex.I*s)
    = (Complex.I*Complex.I)*(s-r) by ring, Complex.I_mul_I]
  ring

/-- Deal with a small missing mass in a real test after decoding. -/
theorem normalize (u a b τ e : ℝ) (mass : 1-2*τ ≤ u)
    (top : u ≤ 1) (l : -1 ≤ a) (h : a ≤ 1)
    (lower : -e ≤ u*a-b) (upper : u*a-b ≤ e) :
    -(e+2*τ) ≤ a-b ∧ a-b ≤ e+2*τ := by
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr top) (show 0 ≤ 1+a by linarith)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr top) (sub_nonneg.mpr h)]

theorem conditionalScore (p h t u x : ℝ) (low : 1 ≤ 2*h*p)
    (hp : 0 ≤ h) (hu : 0 ≤ u) (tv : p*u ≤ t) (score : x ≤ 2*u) :
    x ≤ 4*h*t := by
  nlinarith [mul_le_mul_of_nonneg_right low hu, mul_le_mul_of_nonneg_left tv hp]

#print axioms stationary
#print axioms marked
#print axioms unit
#print axioms normalize
#print axioms conditionalScore
end SingleSiteClock
