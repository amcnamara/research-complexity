import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RealCutPhase

-- Trace pairing in the first oriented eigenbasis.
theorem split (a a' b b' c s : ℝ) :
    a * (b*c^2 + b'*s^2) + a' * (b*s^2 + b'*c^2) =
    c^2 * (a*b + a'*b') + s^2 * (a*b' + a'*b) := by
  ring

theorem weight (a a' b b' : ℝ) :
    (a*b + a'*b') + (a*b' + a'*b) = (a+a')*(b+b') := by
  ring

-- Contractive on pointwise real and imaginary root errors.
theorem contract (c s u v : ℝ) (h : c^2+s^2=1) :
    (c*u)^2 + (s*v)^2 ≤ u^2+v^2 := by
  have h' : u^2+v^2-((c*u)^2+(s*v)^2) = (s*u)^2+(c*v)^2 := by
    linear_combination -(u^2+v^2)*h
  linarith [sq_nonneg (s*u), sq_nonneg (c*v)]

#print axioms split
#print axioms weight
#print axioms contract
end RealCutPhase
