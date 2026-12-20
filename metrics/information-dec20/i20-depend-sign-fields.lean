import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace FieldShift

/-- Scalar version after expanding the symmetric quadratic.
h is the local linear increment, c the cross term and d the own term. -/
theorem cancel (base total square h c d : ℝ) :
    base + (h + d/2) - (total + c + h + d) + (square + 2*c + d)/2 =
      base - total + square/2 := by
  linarith

/-- Under the same move the cutoff sees exactly the old vector. -/
theorem cutoff (h c d : ℝ) : h+d-(c+d) = h-c := by
  linarith

/-- At the actual input a large score deficit transfers to a true
conditional deficit as long as the own curvature is bounded below. -/
theorem predict (h trueGap curvature M threshold : ℝ)
    (law : trueGap = h + curvature/2)
    (lower : -M ≤ curvature)
    (deficit : threshold + M/2 ≤ h) :
    threshold ≤ trueGap := by
  linarith

theorem largePositive (h trueGap curvature C threshold : ℝ)
    (law : trueGap = h + curvature/2)
    (range : -C ≤ h)
    (diagonal : 2*(threshold+C) ≤ curvature) :
    threshold ≤ trueGap := by
  linarith

#print axioms cancel
#print axioms cutoff
#print axioms predict
#print axioms largePositive
end FieldShift
