import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PartialHint

/-- Projected minimization, and loss on converting to a rational unit vector. -/
theorem seed (s h p q a : ℝ) (hs : 0 ≤ s)
    (pop : 1-s^2/2-1/1000000 ≤ p)
    (lower : (1-1/1000000)*p ≤ q)
    (near : q ≤ a+1/1000000)
    (upper : a ≤ 7/8+2/1000000)
    (round : s-1/2048 ≤ h) : 2/5 ≤ h := by
  have high : 49/100 ≤ s := by
    by_contra! small
    nlinarith
  linarith

theorem clip_cost (e : ℝ) (h : e ≤ 1/1000000) :
    e + 6/1000000 ≤ 1/100000 := by linarith

/-- Subtracting the matrix noise from both residuals leaves an error
term that only tests the difference of two rank-r matrices. -/
theorem cancel (y x a : ℝ) :
    (y-x)^2 - (y-a)^2 = (x-a)^2 - 2*(x-a)*(y-a) := by ring

/-- Use sqrt(2) ≤ 3/2 on the spectral perturbation term. -/
theorem truncate (d e : ℝ) (he : 0 < e)
    (excess : d^2 ≤ 2*(e+3*e/2)*d + 2*e^2) :
    d ≤ 6*e := by
  by_contra! big
  nlinarith [mul_pos (sub_pos.mpr big) (show 0 < d+e by linarith)]

theorem normalize (s t d : ℝ) (hs : 1/5 ≤ s) (ht : 0 ≤ t)
    (hd : d ≤ 6/100000) (h : s*t ≤ 2*d) :
    2*(t+1/2048)+1/40+1/80 < 1/20 := by
  have h' := mul_le_mul_of_nonneg_right hs ht
  linarith

#print axioms seed
#print axioms clip_cost
#print axioms cancel
#print axioms truncate
#print axioms normalize
end PartialHint
