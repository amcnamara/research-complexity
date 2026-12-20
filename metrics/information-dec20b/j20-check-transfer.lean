import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MenuCheck

/-- The score difference costs one weight, since the correction also increases. -/
theorem deletion (o c w : ℝ) (ho : 0 ≤ o) (ho' : o ≤ w)
    (hc : 0 ≤ c) (hc' : c ≤ w) : |o-c| ≤ w := by
  rw [abs_le]
  constructor <;> linarith

/-- A centered score increment has second moment no larger than the
second moment measured from the empty-slot baseline. -/
theorem centered (v m B : ℝ) (hv : v ≤ B) :
    v - 2*m*m + m^2 ≤ B := by
  nlinarith [sq_nonneg m]

/-- Freedman exponent after cancelling B/M from the denominator. -/
theorem tail (η : ℝ) (h : η ≤ 1) :
    2*(1+η/2)*(3*η^2/16) ≤ (3*η/4)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg η)]

/-- The same sign comparison controls both stages of clipping. -/
theorem push (r q p u v : ℝ) (hr : r ≤ q) (hs : r ≤ p)
    (hu : u ≤ v) :
    min u r ≤ min v (min q p) := by
  exact le_min (le_trans (min_le_left _ _) hu)
    (le_trans (min_le_right _ _) (le_min hr hs))

#print axioms deletion
#print axioms centered
#print axioms tail
#print axioms push
end MenuCheck
