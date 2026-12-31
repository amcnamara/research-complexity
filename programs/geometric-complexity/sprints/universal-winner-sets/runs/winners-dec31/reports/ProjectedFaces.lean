import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Finite comparisons in the projection test. A gap is the value at a
   selected word minus that at a rival. No uniqueness of lift is used. -/
namespace WinnerProjection

/-- Scalar equality along two prices, after restricting the second to
the three first faces, determines their support equality in that direction. -/
theorem subtractRay (a b c x y z t : ℝ) (ht : 0 < t)
    (first : a = b + c) (ray : a + t*x = b + t*y + (c + t*z)) :
    x = y + z := by
  apply mul_left_cancel₀ ht.ne'
  rw [mul_add]
  linarith

/-- A strictly losing outsider stays out in the cone when the transverse
part of its score difference is bounded by less than the positive gap. -/
theorem coneGap (α β first second err budget : ℝ)
    (ha : 0 ≤ α) (hb : 0 < β) (hf : 0 ≤ first)
    (hs : budget < second) (he : -(β * budget) ≤ err) :
    0 < α * first + β * second + err := by
  linarith only [mul_nonneg ha hf, mul_lt_mul_of_pos_left hs hb, he]

/-- The two signs of each transverse coordinate of a nonpositive price
test force its disappearance if the secondary coefficient vanishes. -/
theorem collapse (L t : ℝ) (hl : 0 < L)
    (pos : L*t ≤ 0) (neg : -(L*t) ≤ 0) : t = 0 := by
  have he : L*t = 0 := by linarith
  exact (mul_eq_zero.mp he).resolve_left hl.ne'

/-- At any further first price the nonpositive derivative change
cannot undo the designated strict loss. -/
theorem simultaneous (g adj L : ℝ) (h : g < L) (ha : adj ≤ 0) :
    g - L + adj < 0 := by linarith

#print axioms subtractRay
#print axioms coneGap
#print axioms collapse
#print axioms simultaneous
end WinnerProjection
