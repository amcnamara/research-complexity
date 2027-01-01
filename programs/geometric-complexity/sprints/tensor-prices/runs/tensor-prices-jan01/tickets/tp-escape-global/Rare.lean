import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Admitted array bounds in rare.md. -/
namespace Rare

/-- A whole high demand budget controls the sum of two different misses. -/
theorem misses (a i j h x y v : ℝ) (big : 45/100*a ≤ v)
    (cap : h+v ≤ a) (pair : x+y ≤ h) (one : a-i ≤ x) (two : a-j ≤ y) :
    h ≤ 55/100*a ∧ 145/100*a ≤ i+j := by
  constructor <;> linarith

/-- Subtract the common marginal once. Do not sum absolute demands. -/
theorem two (a i j c di dj u : ℝ) (pos : 0 ≤ a)
    (both : 145/100*a ≤ i+j) (left : 9*i ≤ di) (right : 9*j ≤ dj)
    (total : u ≤ 1155/100*a) (ci : c ≤ i) (cj : c ≤ j) :
    2*c ≤ di+dj-u := by
  linarith

/-- Average twenty-subset signs after establishing twice the residual
mass on each subset. Clear the denominator of the averaged sign first. -/
theorem longer (w c d p : ℝ) (size : 20 ≤ w) (mass : 0 ≤ c)
    (demand : 2*w*c ≤ 20*d)
    (signs : 0 ≤ w*(w-1)*c-20*(w-1)*d+20*19*p) :
    0 ≤ c-d+p := by
  have h : 0 ≤ 20*d-(w+19)*c := by
    nlinarith [mul_nonneg (show 0 ≤ w-19 by linarith) mass]
  nlinarith [mul_nonneg (show 0 ≤ w-20 by linarith) h]

/-- No further high label can decrease the loss. -/
theorem third (x y z a b : ℝ) (triple : 2 ≤ x+y+z)
    (left : 0 ≤ 1-x-z+a) (right : 0 ≤ 1-y-z+b) :
    0 ≤ -z+a+b := by linarith

#print axioms misses
#print axioms two
#print axioms longer
#print axioms third
end Rare
