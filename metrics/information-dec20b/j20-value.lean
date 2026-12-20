import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ValueTree

/-- Inductive weighted telescoping on successive level differences. -/
theorem telescope (x y t s a b : ℝ) (ht : 0 < t) (hs : 0 < s)
    (hx : x^2 ≤ t*a) (hy : y^2 ≤ s*b) :
    (x+y)^2 ≤ (t+s)*(a+b) := by
  apply le_of_mul_le_mul_left _ (mul_pos ht hs)
  nlinarith only [sq_nonneg (s*x-t*y),
    mul_le_mul_of_nonneg_left hx (mul_pos hs (add_pos ht hs)).le,
    mul_le_mul_of_nonneg_left hy (mul_pos ht (add_pos ht hs)).le]

/-- At one level Jensen is the nonnegativity of the mean square
    deviation. This is its two-children step. -/
theorem children (a b c : ℝ) :
    2*(a-(b+c)/2)^2 ≤ (a-b)^2+(a-c)^2 := by
  nlinarith only [sq_nonneg (b-c)]

/-- The off-diagonal terms cancel for the two orientations. -/
theorem rotation (x y z w : ℝ) :
    ((x+y)*(z-w)+(z+w)*(x-y))/4 = (x*z-y*w)/2 := by
  ring

/-- A dominated projection which loses little mass loses little L². -/
theorem projection (h : ℝ) (hp : 0 ≤ h) (hq : h ≤ 1) :
    (h-1)^2 ≤ 1-h := by
  nlinarith only [mul_nonneg hp (sub_nonneg.mpr hq)]

/-- Allow a small loss in the two-plus cell, then transfer from the
    root sign seminorm to the root's Gaussian coordinate. -/
theorem root (p m r a z : ℝ) (hp : 409/1000 ≤ p) (hm : 999/1000 ≤ m)
    (hr : 0 ≤ r) (hr' : r^2 ≤ 41/100)
    (ha : 0 ≤ a) (ha' : 4*p-2+m ≤ a^2)
    (hz : a ≤ z+r) : 2/100 < z^2 := by
  have h₁ : r ≤ 641/1000 := by
    by_contra! h
    nlinarith
  have h₂ : 79/100 ≤ a := by
    by_contra! h
    nlinarith
  have : 149/1000 ≤ z := by linarith
  nlinarith

/-- A nonnegative matrix bounded above entrywise inherits the
    weighted square bound, without retaining rank or positivity as a form. -/
theorem trim (f g : ℝ) (hf : 0 ≤ f) (hg : f ≤ g) :
    f^2 ≤ g^2 := by
  nlinarith

#print axioms telescope
#print axioms children
#print axioms rotation
#print axioms projection
#print axioms root
#print axioms trim
end ValueTree
