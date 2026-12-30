import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChangingWalls

/-- A single free-pair contribution to the cut score. -/
theorem binaryCut (x y w : ℝ) (hx : x*x = x) (hy : y*y = y) :
    w*(x*y-(x+y)/2) = -w*(x-y)^2/2 := by
  linarith [congrArg (fun u : ℝ => w*u) hx, congrArg (fun u : ℝ => w*u) hy]

/-- Lower bound for the free support difference from the individual
pair prices and the sum of the single prices. -/
theorem supportGap (a n s h : ℝ) (hs : |n-a| ≤ s) (hh : h ≤ n/2) :
    (a+n)/4 ≤ (a+n+s)/2-h := by
  rcases abs_le.mp hs with ⟨hl, hr⟩
  linarith

/-- If delta factors through the projected free directions on the
descending differences, negative w cannot strictly improve. -/
theorem descent {α : Type} (d w : α → ℝ) (x y : α)
    (h : d x - d y = w x - w y) (hmin : d y ≤ d x) :
    -(w x) ≤ -(w y) := by linarith

/-- Missing a label prevents any nonzero projected displacement
at the all-ones wall. The centers cancel in the differences. -/
theorem missing (r s u t : ℝ) (hr : 0 < r) (hs : 0 < s)
    (hsingle : u = -r*t) (hpair : u = s*t) : u = 0 := by
  have h : (r+s)*t = 0 := by linarith
  have ht := (mul_eq_zero.mp h).resolve_left (by linarith)
  rw [hsingle, ht, mul_zero]

/-- Endpoint slacks alone force a new supporting-face loss. -/
theorem repair (m d old new variation : ℝ)
    (h : old ≤ d) (he : variation = 2*m)
    (hu : variation ≤ (old+new)+(old+new)) : m-d ≤ new := by linarith

#print axioms binaryCut
#print axioms supportGap
#print axioms descent
#print axioms missing
#print axioms repair
end ChangingWalls
