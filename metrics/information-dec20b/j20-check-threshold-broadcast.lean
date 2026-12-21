import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ThresholdCheck

/-- An exit cannot rejoin a prefix-closed pilot tree, even if subsequent
digits also match the public table. -/
theorem erased (kept : ℕ → Prop)
    (down : ∀ i j, i ≤ j → kept j → kept i)
    (d stop : ℕ) (h : ¬ kept d) (ho : d ≤ stop) : ¬ kept stop :=
  fun hs => h (down d stop ho hs)

/-- Two frontier intervals meeting one cut have the same depth. -/
theorem noStack (kept : ℕ → Prop) (d e : ℕ)
    (hd : ¬ kept d) (he : ¬ kept e)
    (pd : ∀ k < d, kept k) (pe : ∀ k < e, kept k) : d = e :=
  le_antisymm (le_of_not_gt fun h => he (pd e h)) (le_of_not_gt fun h => hd (pe d h))

/-- Scaled total variance of the sum over k selected cells. The
true observation lies among them with probability p. -/
theorem countNoise (q p k : ℝ) :
    (1-p)*(k*q*(1-q) + (0 - (1-2*q)*p)^2)
      + p*(k*q*(1-q) + (1-2*q - (1-2*q)*p)^2)
    = k*q*(1-q) + (1-2*q)^2*p*(1-p) := by ring

theorem aggregateSignal (p : ℝ) :
    p * (1-p) ≤ p := by nlinarith [sq_nonneg p]

#print axioms erased
#print axioms noStack
#print axioms countNoise
#print axioms aggregateSignal

end ThresholdCheck
