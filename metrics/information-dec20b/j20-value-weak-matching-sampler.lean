import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeakMatching

theorem activate (q b s : ℝ) (prob : (1-q)^3 = 1-b) :
    (1-q)^3 + (1-(1-q)^3)*(1+s) = 1+b*s := by
  rw [prob]
  ring

theorem squareUpdate (a d y : ℝ) (sign : y^2 = 1) :
    (d+a*y)^2 - d^2 = a^2 + 2*a*d*y := by
  linear_combination a^2 * sign

theorem postCross (p b s : ℝ) :
    (p*(1+b*s) + p*(1-b*s))/2 = p := by ring

theorem signedAverage (w x u v : ℝ) (mean : w * (u+v) = u-v) :
    (u+v) / 2 * (x*w) = (x*u + (-x)*v)/2 := by
  linear_combination (x/2) * mean

theorem rowCharge (r B C W V L : ℝ) (pos : 0 ≤ C)
    (bound : 2*r^2*L ≤ 2*W + C*V)
    (noise : W ≤ B) (energy : V ≤ B) :
    2*r^2*L ≤ (2+C)*B := by
  nlinarith

theorem gap (m b h z : ℝ) (high : b*m/2 ≤ h)
    (small : z ≤ b*m/4) : b*m/4 ≤ h-z := by linarith

#print axioms activate
#print axioms squareUpdate
#print axioms postCross
#print axioms signedAverage
#print axioms rowCharge
#print axioms gap

end WeakMatching
