import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlappingBundles

/-- Disjoint edges have no contribution and incident neighbors
each contribute twice. Divide pair entries by r(r-1) here. -/
theorem contrast (q s a b : ℝ) :
    (2*q-2)*s + 2*(a-s) + 2*(b-s) - 2*a - 2*b = 2*(q-3)*s := by ring

/-- Lower bound on the ordering gap after pinning, r ≥ 4. -/
theorem pinGap (r b total : ℝ) (hr : 4 ≤ r) (hb : 0 < b) (ht : 0 ≤ total) :
    b*r*(r-1) < 3*b*(r-1)^2 + 4*(r-1)*(r-2)*total - 2*r*(r-1)*total := by
  have h₁ : 0 < b*(r-1)*(2*r-3) :=
    mul_pos (mul_pos hb (by linarith)) (by linarith)
  have h₂ : 0 ≤ (r-1)*(r-4)*total :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) ht
  linarith

/-- A single threshold separates every true edge from all other pairs,
including ties between their unperturbed levels. -/
theorem gap (radius pos neg correction₁ correction₂ : ℝ)
    (h₁ : 2*radius ≤ pos) (h₂ : neg ≤ 0)
    (h₃ : -radius < correction₁) (h₄ : correction₂ < radius) :
    neg + correction₂ < radius ∧ radius < pos + correction₁ := by
  constructor <;> linarith

/-- Check the only possible clique cut coefficient, indexed by
the hit count on a pair, times r(r-1). -/
theorem coefficient (r hits insidePair : ℝ) (hr : 4 ≤ r)
    (cases' : (hits = 0 ∧ insidePair = 0) ∨ (hits = 1 ∧ insidePair = 0) ∨
      (hits = 2 ∧ insidePair = 1)) :
    |2-r*hits+r*(r-1)*insidePair| ≤ r*(r-1) := by
  rw [abs_le]
  rcases cases' with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;>
    constructor <;> nlinarith [sq_nonneg (r-4)]

/-- In the alternative contrast the unknown row degree times the
common coefficient can be read from edge totals among variables. -/
theorem rowSum (q d total : ℝ) :
    (q-3)*d + (q-1)*d + (2*total-d) = (2*q-5)*d + 2*total := by ring

#print axioms contrast
#print axioms pinGap
#print axioms gap
#print axioms coefficient
#print axioms rowSum
end OverlappingBundles
