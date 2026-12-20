import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedFlow

/-- A corner obtained from the half-penalty cube test still has slack
for the rounded witnesses. -/
theorem corner (e r s lam : ℝ)
    (test : |e| ≤ lam/2) (grid : |r| ≤ lam/4) (round : |s| ≤ lam/8) :
    |e+r+s| ≤ lam := by
  have h := abs_le.mp test
  have g := abs_le.mp grid
  have k := abs_le.mp round
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Cost cancellation between the current layer and its children.
Here pay is the local penalty and cost is the sum of child supports. -/
theorem dualStep (yh rb sh penalty dist cost : ℝ)
    (pair : yh-rb ≤ dist) (constraint : rb-sh ≤ penalty)
    (support : sh ≤ cost) :
    yh ≤ dist+penalty+cost := by linarith

/-- From the aggregate residual to a useful scalar coordinate. -/
theorem probe (r total old endpoint count gamma residual : ℝ)
    (pos : 0 < r) (pair : r*99/100 ≤ total)
    (oldSmall : old ≤ r/100) (endpointSmall : endpoint ≤ r/100)
    (round : count*gamma ≤ r/100)
    (expand : total ≤ old+endpoint+residual+count*gamma) :
    r/2 < residual := by linarith

/-- The scalar inverse trace increment, written without division. -/
theorem gain (cost denom d : ℝ) (bound : denom ≤ 2)
    (num : d^2 ≤ cost*denom) (pos : 0 ≤ cost) :
    d^2/2 ≤ cost := by nlinarith

#print axioms corner
#print axioms dualStep
#print axioms probe
#print axioms gain
end PairedFlow
