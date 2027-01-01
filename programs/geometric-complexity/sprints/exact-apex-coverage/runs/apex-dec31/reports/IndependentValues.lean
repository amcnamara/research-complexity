import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IndependentValues

/-- The recurrence is normalized by the band scale times the current
    power of 256. Both an addition and the tagged comparison fit. -/
theorem step {a b x y : ℝ} (ha : |a| ≤ 3/256) (hb : |b| ≤ 3/256)
    (hx : |x| ≤ 2) (hy : |y| ≤ 2) :
    |a+b| ≤ 3 ∧ |max (a+x) (b+y)| ≤ 3 := by
  rw [abs_le] at ha hb hx hy
  constructor
  · rw [abs_le]; constructor <;> linarith
  · rcases le_total (a+x) (b+y) with h|h
    · rw [max_eq_right h, abs_le]; constructor <;> linarith
    · rw [max_eq_left h, abs_le]; constructor <;> linarith

/-- Detect the sign on the two endpoints and across every later band. -/
theorem signs {a b x y : ℝ} (ha : |a| ≤ 3/256) (hb : |b| ≤ 3/256)
    (lo : 3/4 ≤ x) (prev : y ≤ 1/2) :
    a+3/4 < b+1 ∧ b+1 < a+5/4 ∧ b+y < a+x := by
  rw [abs_le] at ha hb
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- At the intersection of two affine arms the midpoint defect
    of their upper envelope precludes a linear combination. -/
theorem kink {a b c d p q r s t u : ℝ} (left : a < b) (right : d < c)
    (cross : p = q) (arm : a+c = 2*p)
    (flat : r+t = 2*s)
    (relation : u*max a b + r + (u*max c d + t) = 2*(u*max p q+s)) :
    u = 0 := by
  rw [max_eq_right left.le, max_eq_left right.le, cross, max_self] at relation
  have h : u * (b-a) = 0 := by
    rw [mul_sub]
    have hq : u*a + u*c = 2*(u*q) := by
      rw [← mul_add, arm, cross]
      ring
    linarith
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr left.ne')

#print axioms step
#print axioms signs
#print axioms kink
end IndependentValues
