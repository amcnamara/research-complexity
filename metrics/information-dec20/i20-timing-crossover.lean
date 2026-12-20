import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Crossover

/-- e = sqrt(gain), v = sqrt(deficit), h = distance. Constants
    multiplying the upper bound on m can be rescaled away. -/
theorem interior (h e v m : ℝ) (hh : 0 ≤ h) (he : 0 ≤ e) (hv : 0 ≤ v)
    (bound : m ≤ h+v) :
    e^4*m ≤ (h+e)*(e^2+v^2)^2 := by
  have a : e^4 ≤ (e^2+v^2)^2 := by nlinarith [sq_nonneg (e*v), sq_nonneg (v^2)]
  have b : e^4*v ≤ e*(e^2+v^2)^2 := by
    rcases le_total v e with k | k
    · nlinarith only [mul_le_mul_of_nonneg_left k (sq_nonneg (e^2)),
        mul_le_mul_of_nonneg_left a he]
    · have x := pow_le_pow_left₀ he k 3
      have y := mul_le_mul_of_nonneg_right x (mul_nonneg he hv)
      have z : v^4 ≤ (e^2+v^2)^2 := by nlinarith [sq_nonneg (e*v), sq_nonneg (e^2)]
      nlinarith only [y, mul_le_mul_of_nonneg_left z he]
  nlinarith only [b, mul_le_mul_of_nonneg_left a hh,
    mul_le_mul_of_nonneg_left bound (sq_nonneg (e^2))]

/-- If d dominates both hm and m² then the linear and square-root
    scales can be charged at once. -/
theorem endpoint (h e d m : ℝ) (linear : h*m ≤ d) (curve : m^2 ≤ d) :
    e^2*(h+e)*m ≤ (e^2+d)^2 := by
  have a : 2*e*m ≤ e^2+d := by nlinarith [sq_nonneg (e-m)]
  nlinarith only [mul_le_mul_of_nonneg_right linear (sq_nonneg e),
    mul_le_mul_of_nonneg_right a (sq_nonneg e),sq_nonneg (e^2),sq_nonneg d,
    mul_nonneg (sq_nonneg e) ((sq_nonneg m).trans curve)]

/-- Two off-diagonal entries, divided by a common flag probability
    after rejection and sign averaging. -/
theorem thinning (p q x y : ℝ) (sum : p+q=1) :
    p*x^2+q*y^2-(p*x+q*y)^2 = 4*p*q*((x-y)/2)^2 := by
  nlinarith only [congrArg (fun a : ℝ => a*(p*x^2+q*y^2)) sum]

#print axioms interior
#print axioms endpoint
#print axioms thinning
end Crossover
