import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapSigned

/-- Here u is the signed sum and v the sum over unordered signed pairs. -/
theorem center (k j u v : ℝ) (hits : 2*j = k+u) (square : u^2 = k+2*v) :
    4*(j-1)*(j-2) = k^2-5*k+8 + 2*(k-3)*u + 2*v := by
  have h : j = (k+u)/2 := by linarith
  rw [h]
  nlinarith

/-- On three fixed axes the odd restriction consists of three singletons
    and the product of all three signs. Four sign tests suffice. -/
theorem odd (a b c d : ℝ)
    (pp : a+b+c+6*d = 0) (pm : a+b-c-6*d = 0)
    (mp : a-b+c-6*d = 0) (mm : a-b-c+6*d = 0) :
    a = 0 ∧ d = 0 := by
  constructor <;> linarith

theorem mixed (pure pair other rhs : ℝ)
    (ac : pure+3*other = rhs)
    (abc : pure+3*pair+3*other = rhs) : pair = 0 := by
  linarith

/-- One square contraction evaluated at a nonzero ternary pivot. -/
theorem contracted (x y t : ℝ) (h : t = 1 ∨ t = -1)
    (eq : t*x = t*y) : x = y := by
  rcases h with h | h <;> rw [h] at eq <;> linarith

#print axioms center
#print axioms odd
#print axioms mixed
#print axioms contracted
end OverlapSigned
