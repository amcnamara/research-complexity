import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace IndependentFold

/-- Conversion of added mass into a bound on the square root increment. -/
theorem increment (x y : ℝ) (hx : 0 ≤ x) (h : x ≤ y) :
    (y-x)^2 ≤ y^2-x^2 := by nlinarith

/-- The response with beta = alpha/4 meets the 1+alpha budget. -/
theorem privacy (a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    (1+a/4)/(1-a/4) ≤ 1+a := by
  apply (div_le_iff₀ (by linarith : 0 < 1-a/4)).mpr
  nlinarith

/-- One reveal step in the centered product variance bound. -/
theorem step (a v : ℝ) (r : ℕ) :
    v*(a+v)^r = (a+v)^(r+1)-a*(a+v)^r := by rw [pow_succ]; ring

/-- A zero mass in a map still contributes to variance. -/
theorem quadratic (v d m : ℝ) :
    d*m*(v*v)/d^2 = m/d*v^2 := by
  by_cases hd : d = 0
  · simp [hd]
  field_simp
  ring

#print axioms increment
#print axioms privacy
#print axioms step
#print axioms quadratic

end IndependentFold
