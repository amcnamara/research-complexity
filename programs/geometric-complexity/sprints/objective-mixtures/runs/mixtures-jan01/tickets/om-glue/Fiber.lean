import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureFiber

/-- Mixed differences of a quadratic do not depend on the fixed labels. -/
theorem exchange (x y u v a b : ℝ) :
    (x+u+a)*(y+v+b)-(x+u)*(y+v)-(x+a)*(y+b)+x*y = u*b + a*v := by
  ring

/-- In one output coordinate, two disjoint affine representations allow
    three tight exchanges to pay for the otherwise missing exchange. -/
theorem projected (x y a b p q r s : ℝ) (h : p = r) (g : q = s) :
    x*q+y*p = (a*q+y*r) + (x*s+b*p) - (a*s+b*r) := by
  rw [h, g]
  ring

/-- A conditional label change has the same value after moving a
    different slot, so the extra pin shows this change is zero. -/
theorem with_pin (u v pu pv : ℝ)
    (mixed : pu - pv - u + v = 0) (t1 : pu = 0) (t2 : pv = 0) : u = v := by
  linarith

/-- Two pins give the all-filler mask, which is not itself tight. -/
theorem empty (empty first second both : ℝ)
    (mixed : both - first - second + empty = 0)
    (hp : first = 0) (hq : second = 0) (hpq : both = 0) : empty = 0 := by
  linarith

/-- Small signed adjustments of the positive tight weights are allowed. -/
theorem mass (weight coeff step : ℝ) (hs : 0 ≤ step)
    (he : step*(|coeff|+1) < weight) :
    0 < weight - step*coeff := by
  have hh := mul_le_mul_of_nonneg_left (le_abs_self coeff) hs
  linarith

theorem fixed (base child witness step : ℝ) (h : child = witness) :
    base + step * child - step * witness = base := by
  rw [h]
  ring

#print axioms exchange
#print axioms projected
#print axioms with_pin
#print axioms empty
#print axioms mass
#print axioms fixed
end MixtureFiber
