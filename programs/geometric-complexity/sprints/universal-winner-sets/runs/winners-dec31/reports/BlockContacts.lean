import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockContacts

/-- Sum of pivot, miss, pair and oriented terms in the prior identity. -/
theorem pivot (t count miss extra hit none : ℝ) :
    (1-hit) + (miss-none*t) + (t-1)*(t-hit) +
       (count*extra-t*(1-none-hit)) =
    (1-t)^2 + miss + count*extra := by ring

/-- One fixed pivot. The other labels enter only by singles and pairs. -/
theorem fixedPivot (t pairs bit misses extra count : ℝ) :
    (1-bit) + misses + bit*t + 2*pairs + count*extra - (1-bit)*t =
      1-(bit+t) + 2*(bit*t+pairs) + misses + count*extra := by ring

/-- The forbidden triangle is nonpositive on the two branches of its first bit. -/
theorem triangle (x y z : ℝ) (b : x = 0 ∨ x = 1)
    (hy : 0 ≤ y) (hy' : y ≤ 1) (hz : 0 ≤ z) (hz' : z ≤ 1) :
    x*y + x*z - y*z - x ≤ 0 := by
  rcases b with rfl | rfl
  · nlinarith [mul_nonneg hy hz]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hy') (sub_nonneg.mpr hz')]

theorem gap : (1:ℝ)/2 + 1/2 - 0 - 1/2 = 1/2 := by ring

/-- A strictly charged box loss vanishes at a contact. -/
theorem fixedCorner (loss rest : ℝ) (h : 0 ≤ loss) (g : 0 ≤ rest)
    (e : loss + rest = 0) : loss = 0 := by linarith

#print axioms pivot
#print axioms fixedPivot
#print axioms triangle
#print axioms gap
#print axioms fixedCorner
end BlockContacts
