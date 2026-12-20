import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GapFreeSuffix

/-- True objective on an adaptively selected span. a and b measure
sampling and entry perturbation at rank D. w is the threshold loss.
p and p' are optimal and selected population captures. -/
theorem excess (p p' e v h s z a b w : ℝ)
    (sample : p ≤ e+a) (noisy : e ≤ h+b)
    (threshold : h ≤ s+w) (back : s ≤ v+b)
    (capture : v ≤ z) (population : z ≤ p'+a) :
    1-p' ≤ (1-p)+2*a+2*b+w := by
  linarith

/-- The clean compressed Gram lower bound from an operator norm error. -/
theorem conditioning (u lower η q : ℝ) (h : lower*q ≤ u + η*q) :
    (lower-η)*q ≤ u := by
  linarith

/-- Rational Jacobi rotates a symmetric pair to at most half its former
absolute value. All other off-diagonal squared contributions are conserved. -/
theorem progress (E E' b b' : ℝ) (drop : E' = E - 2*b^2 + 2*b'^2)
    (half : 4*b'^2 ≤ b^2) :
    E' ≤ E - 3*b^2/2 := by
  linarith

#print axioms excess
#print axioms conditioning
#print axioms progress
end GapFreeSuffix
