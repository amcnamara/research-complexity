import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PilotBoundary

/-- Signed cosine test under ideal and independent laws.
p = E F Hhat, q = E F E Hhat, h = E |H|. -/
theorem lower {p q h b₁ b₂ e tv : ℝ}
    (first : q ≤ b₁ + e) (second : (1-b₂)/2 ≤ h)
    (close : h ≤ p+e) (variation : p-q ≤ 2*tv) :
    ((1-b₂)/2-b₁-2*e)/2 ≤ tv := by
  linarith

#print axioms lower
end PilotBoundary
