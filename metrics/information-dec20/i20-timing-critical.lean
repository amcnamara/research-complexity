import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CriticalCHSH

/-- c,d are the two response lengths. The linear angular terms cancel
    at q = p*r, leaving this exact sum of squares. -/
theorem silentLoss (p q r c d z : ℝ)
    (transition : q = p*r)
    (plus : c^2 = 1-z) (minus : d^2 = r^2+z) :
    2*(p+q*r-(p*c+q*d)) = p*((1-c)^2+(d-r)^2) := by
  rw [transition]
  linarith only [congrArg (fun a : ℝ => p*a) plus, congrArg (fun a : ℝ => p*a) minus]

/-- A fourth-moment bound for the skew response. -/
theorem skewTail (s k t : ℝ) (unit : s^2 + k^2 = 1)
    (large : t^2 ≤ k^2) :
    t^2*k^2 ≤ 4*(1-s)^2 := by
  have hs : 0 ≤ 4-(1+s)^2 := by
    nlinarith [sq_nonneg (1-s), sq_nonneg k]
  have a : k^2 = (1-s)*(1+s) := by linarith
  calc
    t^2*k^2 ≤ k^2*k^2 := mul_le_mul_of_nonneg_right large (sq_nonneg k)
    _ = (1-s)^2*(1+s)^2 := by rw [a]; ring
    _ ≤ _ := by nlinarith only [mul_nonneg (sq_nonneg (1-s)) hs]

/-- x is the nonnegative ratio of quartic deficit to requested gain. -/
theorem balance (x : ℝ) (hx : 0 ≤ x) :
    256*x ≤ 27*(1+x)^4 := by
  have a : 0 ≤ 3*x^2+14*x+27 := by nlinarith
  linarith only [mul_nonneg (sq_nonneg (3*x-1)) a]

#print axioms silentLoss
#print axioms skewTail
#print axioms balance
end CriticalCHSH
