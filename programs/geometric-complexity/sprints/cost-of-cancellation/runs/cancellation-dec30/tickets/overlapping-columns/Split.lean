import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlappingColumns

/-- Offsets at an inactive copy vanish. -/
theorem inactive (o g : ℝ) (ho : 0 ≤ o) (hlen : o ≤ g) (hz : g = 0) :
    o = 0 := by linarith

/-- The visible equality fixes the size of the active payment
up to the width of the base projection, for any preimage. -/
theorem active (M support v v' base target B residual : ℝ)
    (heq : base + M * v' = target + M * v)
    (width : target - base ≤ B)
    (paid : M * (support - v') ≤ residual) :
    M * (support - v) - B ≤ residual := by
  linarith

/-- Clipping at a star with a bounded contribution from the base. -/
theorem star (M gap old offset B : ℝ)
    (hold : 0 ≤ old) (hoff : offset ≤ B) :
    M * gap - B ≤ max (old + M * gap - offset) 0 := by
  apply le_trans _ (le_max_left _ _)
  linarith

/-- Mean squared gap on one edge. The second moment is bounded
below by the square of the mean on the polygon. -/
theorem distance (u a b nearest : ℝ) (ha : a^2 ≤ b) (hne : nearest ≤ 1/4) :
    (u-a)^2 - 1/4 ≤ u^2 - nearest - (2*a*u - b) := by
  linarith

/-- A common translation has the same mean at both prices. -/
theorem twoPrices (u u' a : ℝ) :
    (u - u')^2 / 2 ≤ (u - a)^2 + (u' - a)^2 := by
  linarith [sq_nonneg (u + u' - 2*a)]

#print axioms inactive
#print axioms active
#print axioms star
#print axioms distance
#print axioms twoPrices

end OverlappingColumns
