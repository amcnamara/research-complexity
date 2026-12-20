import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DriftingReveal

/-- In the uniform-time mixture of a nearest-neighbor walk the
backward step costs at most b times the first difference norm. -/
theorem walk (u v a b s : ℝ) (cost : a*u ≤ v+b*u)
    (time : s*v ≤ 2) (hs : 0 ≤ s) :
    s*(a-b)*u ≤ 2 := by
  nlinarith [mul_le_mul_of_nonneg_left cost hs]

theorem drift (q : ℝ) : (1-q)^2-q^2 = 1-2*q := by ring

/-- Normalized chirp has the prescribed conditional mean after
one newly revealed label. -/
theorem conditional (p q f g h : ℝ)
    (proper : -(1-p)*f + p*(q*g+(1-q)*h) = 0) :
    p*(q*g+(1-q)*h) = (1-p)*f := by linarith

/-- The lost energy under adding labels from one group. -/
theorem rms (old new cross r : ℝ)
    (mean : cross = r*old) :
    old + new - 2*cross = new-old + 2*(1-r)*old := by
  rw [mean]
  ring

/-- Proper unit phases for a biased reveal. -/
theorem modulus (ρ c s : ℝ) (circle : c^2+s^2=1) :
    c^2+(ρ*s)^2 = 1-(1-ρ^2)*s^2 := by
  linarith

/-- Move between the two paths without changing either margin. -/
theorem move (k l a b u v t : ℝ) :
    (k+t)+(l-t) = k+l ∧
    (a+u-v)+(b+v)=a+u+b ∧
    (k+t-(a+u))+(l-b) = (k-(a+u-v))+(l+t-(b+v)) := by
  constructor
  · ring
  constructor <;> ring

#print axioms walk
#print axioms drift
#print axioms conditional
#print axioms rms
#print axioms modulus
#print axioms move
end DriftingReveal
