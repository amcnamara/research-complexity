import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CutSlack

/-- t removed positions, d residual entropy deficit, b exceptional wires,
e extra copies, l missing labels, c constant positions. -/
theorem loss (slack t d h f m b e l c : ℝ)
    (nt : 0 ≤ t) (nd : 0 ≤ d) (nb : 0 ≤ b)
    (definition : slack = f + 50*h - 16*m)
    (density : d + (177/550)*t ≤ h)
    (old : 16*(m-t)-40*d ≤ f)
    (total : 16*(m-t)-51*d ≤ f - b/21)
    (occupied : 16*(m-t)-51*d ≤ f - e - b/21)
    (missing : l ≤ 51*d + 20*b/21)
    (fixed : 4*c ≤ d+b) :
    h ≤ 4*slack ∧ b ≤ 24*slack ∧ t+l+e+c ≤ 46*slack ∧
    4*t+d+b ≤ 68*slack := by
  have base : t/11 + 10*d ≤ slack := by linarith
  have ns : 0 ≤ slack := by linarith
  have tmax : t ≤ 11*slack := by linarith
  have dmax : d ≤ slack/10 := by linarith
  have bmax : b ≤ (231/10)*slack := by linarith
  have emax : e ≤ (11/10)*slack := by linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem clipping (z : ℝ) :
    (16/7)*(1-z)^2 - (1-8*z/7) = (4*z-3)^2/7 := by ring

#print axioms loss
#print axioms clipping
end CutSlack
