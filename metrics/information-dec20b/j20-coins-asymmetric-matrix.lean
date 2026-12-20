import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedDrift

/-- For independent copies with a norm gap on opposite labels. -/
theorem spread (second meanSq error lam gap : ℝ)
    (moment : 2*second - 2*meanSq = error)
    (bound : second ≤ 1) (separation : 2*lam*lam*gap ≤ error) :
    meanSq ≤ 1 - lam^2*gap := by linarith

/-- Two cross terms in the nine-term Gram expansion improve. -/
theorem gram (xi a b c d e f g h i : ℝ)
    (ha : a ≤ 1) (hb : b ≤ 1-xi) (hc : c ≤ 1)
    (hd : d ≤ 1-xi) (he : e ≤ 1) (hf : f ≤ 1)
    (hg : g ≤ 1) (hh : h ≤ 1) (hi : i ≤ 1) :
    (a+b+c+d+e+f+g+h+i)/9 ≤ 1-2*xi/9 := by linarith

theorem predictable (s p v w xi : ℝ)
    (cond : v ≤ (1-2*xi/9)*p)
    (mark : w = (1-s)*p+s*v)
    (hs : 0 ≤ s) : w ≤ (1-2*s*xi/9)*p := by
  linarith [mul_le_mul_of_nonneg_left cond hs]

/-- The second circular moment determines the largest real
feature variance via the unit vector (a,b). -/
theorem feature (a b u v : ℝ) (unit : a^2+b^2=1) :
    ((a^2-b^2)*u+2*a*b*v)^2+((a^2-b^2)*v-2*a*b*u)^2 =
    u^2+v^2 := by
  calc
    _ = (a^2+b^2)^2*(u^2+v^2) := by ring
    _ = _ := by rw [unit]; ring

/-- The three proposed weights in the mixed-norm test cannot coexist. -/
theorem spikes (a b c A B C : ℝ) (s : a+b+c=1) (t : A+B+C=1)
    (first : A < a) (second : B < b) (third : C < c) : False := by linarith

#print axioms spread
#print axioms gram
#print axioms predictable
#print axioms feature
#print axioms spikes
end OrderedDrift
