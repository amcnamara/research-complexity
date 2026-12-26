import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PairedLink

/-- (a+bj)(c-dj) in quaternion coordinates, and the ordinary product bd. -/
theorem six (a b c d e f g h : ℝ) :
    (a*e-b*f+c*g+d*h)^2 + (a*f+b*e+d*g-c*h)^2 +
    (-a*g+b*h+c*e+d*f)^2 + (-a*h-b*g+d*e-c*f)^2 +
    (c*g-d*h)^2 + (c*h+d*g)^2 =
    (a^2+b^2+c^2+d^2)*(e^2+f^2+g^2+h^2)+(c^2+d^2)*(g^2+h^2) := by ring

/-- Scalar compression cannot lose just one row of the tilted form.
The two principal two-by-two minors of the lost row would vanish. -/
theorem one_row {a b c d s : ℝ} (ha : 1-s = a^2) (hb : 1-s = b^2)
    (hc : 2-s = c^2) (hd : 2-s = d^2) (h1 : a*b = 0) (h2 : c*d = 0) : False := by
  rcases mul_eq_zero.mp h1 with h|h <;>
    rcases mul_eq_zero.mp h2 with g|g <;> subst_vars <;> nlinarith

/-- Eight repeated copies of I+J, where J^2=-I, give 16 I. -/
theorem eight (x y : ℝ) :
    let step : ℝ × ℝ → ℝ × ℝ := fun p => (p.1 - p.2, p.1 + p.2)
    step (step (step (step (step (step (step (step (x,y)))))))) = (16*x, 16*y) := by
  dsimp
  congr 1 <;> ring

#print axioms six
#print axioms one_row
#print axioms eight
end PairedLink
