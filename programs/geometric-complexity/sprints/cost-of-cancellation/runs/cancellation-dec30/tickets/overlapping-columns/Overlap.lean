import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlappingColumns

/-- The non-paying table contributes exactly its negative deficit,
even when its translation loses. -/
theorem join (loss pay other total active inactive : ℝ)
    (ha : active = loss + pay) (hi : inactive = other)
    (ht : total = pay + other) :
    active + inactive = loss + total := by linarith

/-- Clipping the inactive column at itself is exact on every subset. -/
theorem nonstar (f g o f' g' : ℝ) :
    f * max (g - o) 0 + f' * max (g' - g') 0 = f * max (g - o) 0 := by
  simp

/-- The shift at a star is unchanged after removing that column. -/
theorem starJoin (pay other off inactive : ℝ) (hi : inactive = other) :
    max (pay + other - (off + inactive)) 0 = max (pay - off) 0 := by
  rw [hi, add_sub_add_right_eq_sub]

/-- A hidden word coordinate is binary and the range of the
parameter reading has length strictly less than one. -/
theorem separated (b b' v v' : ℝ) (hb : b = 0 ∨ b = 1)
    (hb' : b' = 0 ∨ b' = 1) (hu : v - v' < 1) (hl : v' - v < 1)
    (he : b + v = b' + v') : b = b' ∧ v = v' := by
  rcases hb with h | h <;> rcases hb' with h' | h' <;>
    constructor <;> linarith

#print axioms join
#print axioms nonstar
#print axioms starJoin
#print axioms separated

end OverlappingColumns
