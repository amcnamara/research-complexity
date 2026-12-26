import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Local identities for a tree with planar disk messages. -/
namespace DiskTree

def norm4 (x y z w : ℝ) := x^2+y^2+z^2+w^2

theorem carry (a b c d e f g h : ℝ) :
    norm4 (a*e-b*f-c*g-d*h) (a*f+b*e+c*h-d*g)
      (a*g-b*h+c*e+d*f) (a*h+b*g-c*f+d*e)
    = norm4 a b c d * norm4 e f g h := by
  unfold norm4
  ring

def defect (x y : ℝ) := 1-x^2-y^2

theorem linear_readout (c u v x y : ℝ) :
    2*c*(c+u*x+v*y) = (c*x+u)^2+(c*y+v)^2+c^2*defect x y+(c^2-u^2-v^2) := by
  unfold defect
  ring

/-- Here p and q are one minus the respective first coordinates. -/
noncomputable def weight (t p a : ℝ) := t-3*t^2/2 + 3*t^2/2*((p+1)^2+a^2)

theorem parabolic (s p q a b : ℝ) :
    defect (1-s^2*(p+q+a*b)) (s*(a+b)) =
      weight (s^2) q b * defect (1-p) a + weight (s^2) p a * defect (1-q) b
      + (s^2-9*s^4)*(p^2+q^2) + 6*s^4*(p-q)^2
      + s^4*((p-q)^2+(p-a*b)^2+(q-a*b)^2)
      + 3*s^4*((p*q)^2+(p*b)^2+(q*a)^2) := by
  unfold defect weight
  ring

theorem addition (s c z x y a b : ℝ) (hz : z^2 = 2*c) :
    (1-s^2*(c*(x^2+a)+c*(y^2+b)+(z*x)*(z*y)), s*(z*x+z*y)) =
    (1-(s^2*c)*((x+y)^2+(a+b)), (s*z)*(x+y)) := by
  apply Prod.ext <;> dsimp
  · rw [show z*x*(z*y) = z^2*(x*y) by ring, hz]
    ring
  · ring

theorem leaf (c w d z : ℝ) (hz : z^2 = 2*c) :
    defect (1-c*(d^2+w)) (z*d) = 2*c*w-c^2*(d^2+w)^2 := by
  unfold defect
  rw [mul_pow, hz]
  ring

#print axioms carry
#print axioms linear_readout
#print axioms parabolic
#print axioms addition
#print axioms leaf
end DiskTree
