import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AffineReadings

/-- The interpolation uses the exact old repair coefficients. -/
theorem interpolate (u v x y z r c e b : ℝ)
    (hr : r = (1+b)*x + c*y - e*z) (hb : b = e-c) :
    u + r*(v-u) =
    (1+b)*(u+x*(v-u)) + c*(u+y*(v-u)) - e*(u+z*(v-u)) := by
  rw [hr, hb]
  ring

/-- Scalar test at one direction, after paying for a small interpolation error. -/
theorem combine (protectedCost restCost jitter amount budget : ℝ)
    (h : 0 ≤ protectedCost + restCost + budget/2)
    (hr : -budget/2 ≤ jitter) (hd : budget ≤ amount) :
    0 ≤ protectedCost + restCost + jitter + amount := by linarith

/-- A price gap at the mean gives a fixed probability of earning half of it. -/
theorem good (p a : ℝ) (h : 0 ≤ p*1 + (1-p)*(-a/2)) :
    a ≤ p*(2+a) := by linarith

/-- The cross term alone in the squared deviation yields the uniform tail. -/
theorem cross (a u v : ℝ) : a*u*v ≤ (a*u/2+v)^2 := by
  nlinarith [sq_nonneg (a*u/2), sq_nonneg v]

#print axioms interpolate
#print axioms combine
#print axioms good
#print axioms cross

end AffineReadings
