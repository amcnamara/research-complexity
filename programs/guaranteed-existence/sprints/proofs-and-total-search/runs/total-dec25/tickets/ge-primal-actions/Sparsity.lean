import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Sparsity

/-- Split at any variable with slices of sizes a,b,c, taking the smallest
slice as the multiplier of a complement equation. -/
theorem budget (a b c : ℕ) (ab : a ≤ b) (ac : a ≤ c) :
    a + (a+b)^2 + (a+c)^2 ≤ (a+b+c)^2 := by
  have aa : a ≤ a*a := by
    by_cases ha : a = 0
    · simp [ha]
    · simpa using Nat.mul_le_mul_left a (show 1 ≤ a by omega)
  have bc := Nat.mul_le_mul ab ac
  nlinarith

variable {R : Type*} [CommRing R]

/-- The pivots need only cover absence and one sign. Exchange x and y
to obtain the other sign. The three slices are f, g and h. -/
theorem absent (x y f g h : R) :
    f + x*g + y*h = (-f)*(x+y-1) + x*(f+g) + y*(f+h) := by ring

theorem present (x y f g h : R) :
    f + x*g + y*h = g*(x+y-1) + (f+g) + y*(h-g) := by ring

/-- Eight distinct neighbors per left vertex. Count the unique neighbors
and charge at least two edges to every other neighbor. -/
theorem boundary {k u w : ℕ} (inc : u + 2*(w-u) ≤ 8*k)
    (small : u < k) : w ≤ 5*k := by omega

#print axioms budget
#print axioms absent
#print axioms present
#print axioms boundary

end Sparsity
