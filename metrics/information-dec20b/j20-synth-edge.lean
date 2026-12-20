import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HelperAccess

/-- Each of the two candidate hidden vectors differs from the other
by a common complement. The update is the only other possible offset. -/
theorem fiber {V : Type*} [AddCommGroup V] (u x y : V) (s t : Bool)
    (h2 : u + u = 0)
    (h : x + (if s then u else 0) = y + (if t then u else 0)) :
    x = y ∨ x = y + u := by
  cases s <;> cases t <;> simp at h
  · exact Or.inl h
  · exact Or.inr h
  · right
    rw [← h, add_assoc, h2, add_zero]
  · exact Or.inl h

theorem block (z : ℝ) :
    z + (1-z)*(1/2+(1/2)*(1/2)) = 3/4+z/4 := by ring

/-- Success at most discrepancy outside the small family of characters. -/
theorem split (s total small d : ℝ) (hp : 0 < total) (hs : 0 ≤ small)
    (hd : 0 ≤ d) (h : total*s ≤ small+(total-small)*d) :
    s ≤ small/total+d := by
  rw [← sub_le_iff_le_add, le_div_iff₀ hp]
  linarith [mul_nonneg hs hd]

theorem threshold (n f a : ℝ) (h : f ≤ n/8) (ha : n/4 ≤ a) :
    (f-a)/2 ≤ -n/16 := by linarith

#print axioms fiber
#print axioms block
#print axioms split
#print axioms threshold
end HelperAccess
