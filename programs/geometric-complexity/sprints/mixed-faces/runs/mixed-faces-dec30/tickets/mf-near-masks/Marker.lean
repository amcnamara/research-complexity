import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearMasks.Marker

/-- If the first price leaves little mass on one endpoint, a later
price must nearly minimize at the other endpoint. -/
theorem endpoint (a t s : ℝ) (ha : a ≤ 1/4)
    (gap : (1-a)*(s-t) ≤ 1/4) : s ≤ t+1/3 := by
  by_contra! bad
  have pos : 0 < s-t := by linarith
  nlinarith only [bad, gap, mul_le_mul_of_nonneg_right ha pos.le]

/-- The first index itself is normalized to one if it is the target.
Otherwise beta is the scaled unit target price. -/
theorem dominant (t s beta : ℝ) (large : 2 ≤ beta)
    (ht : t = 1 ∨ beta ≤ t + 1/3) (hs : s ≤ t + 1/3) :
    1 ≤ t ∧ s ≤ 2*t := by
  rcases ht with h | h <;> constructor <;> linarith

/-- The first defect finances a half shift at each other position.
The bound on the tail is the sum of the pointwise ratio bounds. -/
theorem fund (t L η δ : ℝ) (hL : 0 ≤ L)
    (ratio : 4*L ≤ η*t) (defect : η*t-2*L ≤ δ) :
    0 ≤ δ-L/2 := by linarith

/-- Nonnegative corrections for the two bank readings. -/
theorem correct (d u x y : ℝ) (hd : 0 ≤ d)
    (hu : 0 ≤ u) (hu1 : u ≤ 1) (h : x-y ≤ d) :
    0 ≤ d-u*(x-y) := by
  linarith only [mul_le_mul_of_nonneg_left h hu, mul_le_mul_of_nonneg_right hu1 hd]

/-- Transfer a reading at the column marker to the preferred row
position. The three discrepancies are paid by the simplex loss. -/
theorem transfer (t s u x y z w v r d a b : ℝ)
    (ht : 0 ≤ t) (compatible : (t = s ∧ d+a+b = 0) ∨ (2*s ≤ t ∧ d+a+b ≤ 3)) :
    0 ≤ 6*(t-s)-t*(d+a+b) ∧
    t*(r-u*(z+w-1)) + t*(d+v-r) + t*(a-u*(x-z)) + t*(b-u*(y-w)) +
    (6*(t-s)-t*(d+a+b)) = t*(v-u*(x+y-1)) + 6*(t-s) := by
  constructor
  · rcases compatible with ⟨h, k⟩ | ⟨h, k⟩
    · rw [h, k]
      linarith
    · linarith only [h, mul_le_mul_of_nonneg_left k ht]
  · ring

/-- The half-shift factorization uses marginal and agreement masses. -/
theorem half (x y v u : ℝ) :
    2*(v-u*(x+y-1))+1 =
      (u*(1-x)+(1-u)*x) + (u*(1-y)+(1-u)*y) + (1-x-y+2*v) := by ring

#print axioms endpoint
#print axioms dominant
#print axioms fund
#print axioms correct
#print axioms transfer
#print axioms half
end NearMasks.Marker
