import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalEdge
open Complex

/-- Matrix entries for the constant and the two directed terms.
    The same equations allow all contributions to coincide on a loop. -/
noncomputable def edge (a u v t s : ℂ) : ℂ := (a + s*u + t*v)/8

theorem total (a u v : ℂ) :
    edge a u v 1 1 + edge a u v (-1) (-1)
    + edge a u v I (-I) + edge a u v (-I) I = a/2 := by
  unfold edge
  ring

theorem moment (a u v : ℂ) :
    edge a u v 1 1 - edge a u v (-1) (-1)
    + I*(edge a u v I (-I) - edge a u v (-I) I) = u/2 := by
  unfold edge
  have h : I*(I*(v-u)) = -(v-u) := by rw [← mul_assoc, I_mul_I, neg_one_mul]
  linear_combination h / 4

theorem productMoment (x y c : ℂ) :
    4*c*(x/2)*(y/2) = c*x*y := by ring

/-- h is H², t is total TV, u is conditional TV. -/
theorem score (h t u a : ℝ) (mass : u ≤ 4*h*t) (rangeBound : a ≤ 8*u) :
    a ≤ 32*h*t := by linarith

#print axioms total
#print axioms moment
#print axioms productMoment
#print axioms score
end LocalEdge
