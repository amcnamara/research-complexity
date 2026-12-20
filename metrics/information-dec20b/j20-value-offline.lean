import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IndependentFits

/-- Moving the true law through any symmetry of a nearby model. -/
theorem shift {α : Type*} (D : α → α → ℝ) (symm : ∀ x y, D x y = D y x)
    (tri : ∀ x y z, D x z ≤ D x y + D y z)
    (f : α → α) (iso : ∀ x y, D (f x) (f y) = D x y)
    (x y : α) (hy : f y = y) :
    D x (f x) ≤ 2 * D x y := by
  have h := iso y x
  rw [hy, symm y x] at h
  linarith [tri x y (f x)]

/-- A selected atom not accompanied by any of the other atoms
already distinguishes the sets. -/
theorem isolate (u p m : ℝ) (hp : 0 ≤ p)
    (h : 2*m*p ≤ 1/2) (hl : p-2*m*p^2 ≤ u) : p/2 ≤ u := by
  nlinarith [mul_le_mul_of_nonneg_right h hp]

/-- A higher Gray toggle can only reverse the direction of
a lower toggle's displacement. -/
theorem reflect (x y c : ℝ) : |(c-x)-(c-y)| = |x-y| := by
  rw [show c-x-(c-y) = y-x by ring, abs_sub_comm]

/-- Upper error for a bit toggled across the boundary between k-1 and k. -/
theorem boundary (x y k : ℝ) (hx : x ≤ k-1) (hy : k ≤ y) :
    |(2*k-1-x)-x| ≤ 2*|x-y| := by
  rw [abs_of_nonpos (show x-y ≤ 0 by linarith), abs_le]
  constructor <;> linarith

/-- Charge every wrongly thresholded digit to its marginal error. -/
theorem threshold (a b : ℝ) (ha : |a-b| ≤ 1/8) (hb : 1/2 ≤ b) :
    1 ≤ 4*a := by
  linarith [(abs_le.mp ha).1]

/-- Clipping via probability normalization at raw absolute error E. -/
theorem normalization (s e t : ℝ) (h : |s-1| ≤ e)
    (ht : 2*t ≤ |s-1|+e) : t ≤ e := by
  linarith

#print axioms shift
#print axioms isolate
#print axioms reflect
#print axioms boundary
#print axioms threshold
#print axioms normalization
end IndependentFits
