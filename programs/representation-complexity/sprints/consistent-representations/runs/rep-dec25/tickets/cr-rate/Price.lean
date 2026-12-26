import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Price

/-- From the binary relative entropy supports to the signed product price. -/
theorem pay (C D k x y : ℝ) (hc : 0 < C) (hk : k*k ≤ 4*C*D) :
    -(k*x*y) ≤ C*x^2 + D*y^2 := by
  apply le_of_mul_le_mul_left _ hc
  have h := mul_le_mul_of_nonneg_right hk (sq_nonneg y)
  nlinarith only [h, sq_nonneg (2*C*x+k*y)]

/-- For a rank-one reference table ordered as rows (A,C) and (D,B),
    the four centered sign coefficients have the same unsigned mass. -/
theorem table (A B C D r s x y z t : ℝ)
    (h : A*B = C*D) (h0 : A+B+C+D = 1)
    (hr : r = A+C) (hs : s = A+D) :
    A*x*(1-r)*(1-s) + B*y*r*s - C*z*(1-r)*s - D*t*r*(1-s)
      = A*B*(x+y-z-t) := by
  have ha : r*s = A := by
    rw [hr, hs]
    linear_combination A*h0-h
  have hb : (1-r)*(1-s) = B := by nlinarith
  have hc : r*(1-s) = C := by nlinarith
  have hd : (1-r)*s = D := by nlinarith
  calc
    _ = A*x*((1-r)*(1-s)) + B*y*(r*s) - C*z*((1-r)*s) - D*t*(r*(1-s)) := by ring
    _ = A*B*(x+y-z-t) := by rw [ha, hb, hc, hd]; linear_combination (t+z)*h

/-- The constant terms cancel. Signed quadratic remainders are paid by
    the diagonal and opposite-parity contributions in the proof. -/
theorem matching (a b c d e f g h : ℝ) :
    -((1+a)*(1+b)+(1+c)*(1+d)-(1+e)*(1+f)-(1+g)*(1+h)) =
    -(a+b+c+d-e-f-g-h) - (a*b+c*d-e*f-g*h) := by ring

#print axioms pay
#print axioms table
#print axioms matching
end Price
