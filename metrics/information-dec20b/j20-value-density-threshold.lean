import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DensityGame

theorem endpoint (z y t : ℝ) (h : 0 < z) :
    (1-y/z) + y/z*(1+z*t) = 1+y*t := by
  have hh : y/z*z = y := div_mul_cancel₀ y (by linarith)
  nlinarith [congrArg (fun a : ℝ => a*t) hh]

theorem branch (p u v : ℝ) (hm : p*u+(1-p)*v=1) :
    p*(u-1)=(1-p)*(1-v) := by linarith

theorem shiftBound (a l w : ℝ) (ha : 0 ≤ a)
    (hw : (1-l) ≤ (1-w)*(1+a)) (hw' : l ≤ w) :
    w-l ≤ a*(1-l) := by nlinarith

theorem shiftedKL (x y z h d : ℝ)
    (hx : x ≤ h*(d+1)) (hy : y ≤ h)
    (hz : z ≤ h) : x+y+z ≤ h*(d+3) := by linarith

theorem truncation (a t p r : ℝ)
    (ht : 1/8 + 1/10000000000000 < 1-a)
    (hp : 1-a-1/10000000000000000 ≤ t)
    (hr : r ≤ 2*p) (hb : p ≤ 301/10000000000000000) :
    1/8 < t-r := by linarith

#print axioms endpoint
#print axioms branch
#print axioms shiftBound
#print axioms shiftedKL
#print axioms truncation

end DensityGame
