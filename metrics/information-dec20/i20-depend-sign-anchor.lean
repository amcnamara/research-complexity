import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SignAnchor
open Finset

def alt (x : Fin 8 → ℝ) :=
  x 0 - x 1 - x 2 - x 4 + x 3 + x 5 + x 6 - x 7

/-- Completing the last corner without a third-order coefficient. -/
theorem finish (x : Fin 8 → ℝ) (c : ℝ) :
    alt x = (x 0 - x 1 - x 2 - x 4 + x 3 + x 5 + x 6 - c) + (c - x 7) := by
  unfold alt
  ring

/-- The sum of three log factors each missing a position has zero contrast. -/
theorem pairSum (a b c : Fin 4 → ℝ) (x : Fin 8 → ℝ)
    (h : ∀ i, x i = a ⟨i.val % 4, by omega⟩ + b ⟨i.val / 2, by omega⟩ +
      c ⟨i.val % 2 + 2*(i.val/4), by omega⟩) :
    alt x = 0 := by
  unfold alt
  rw [h, h, h, h, h, h, h, h]
  change (a 0 + b 0 + c 0) - (a 1 + b 0 + c 1) - (a 2 + b 1 + c 0) - (a 0 + b 2 + c 2) +
    (a 3 + b 1 + c 1) + (a 1 + b 2 + c 3) + (a 2 + b 3 + c 2) - (a 3 + b 3 + c 3) = 0
  ring

/-- Global cancellation requires a negative contribution of almost
the entire pinned sign gap. Inputs are already oriented. -/
theorem directed (full coarse loss K d g : ℝ)
    (top : d-loss ≤ full) (scale : loss ≤ g/2)
    (mix : coarse = K+full) (dir : -d+g ≤ K) :
    g/2 ≤ coarse := by
  linarith

/-- Relative entropy improves linearly along the opposing shift. -/
theorem gain (base pert h d m penalty : ℝ) (p : 0 ≤ pert)
    (move : pert ≤ base - m*h*d + penalty)
    (cost : penalty ≤ m*h*d/2) :
    m*h*d/2 ≤ base := by
  linarith

#print axioms finish
#print axioms pairSum
#print axioms directed
#print axioms gain
end SignAnchor
