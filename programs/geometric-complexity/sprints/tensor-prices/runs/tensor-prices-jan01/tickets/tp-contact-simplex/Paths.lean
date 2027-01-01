import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PricePaths
open Finset

/-- With a third group present, evaluations at all four completions
of two outside labels recover their quadratic coefficient. -/
theorem coefficient (v x y b : ℝ) (base : v = 0)
    (l : v+x=0) (r : v+y=0) : v + x + y + b = b := by linarith

theorem inside (v x y b : ℝ) (base : v = 0)
    (l : v+x=0) (r : v+y=0) (both : v+x+y+b=0) :
    b = 0 := by linarith

theorem cross (v x y b : ℝ) (base : v = 0)
    (l : v+x=0) (r : v+y=0) (both : 0 ≤ v+x+y+b) :
    0 ≤ b := by linarith

/-- Two vanishing full groups force the cross-block mass to equal
the empty-word value once within-group pairs vanish. -/
theorem total (c l r b : ℝ) (left : c+l=0)
    (right : c+r=0) (both : c+l+r+b=0) : b = c := by linarith

/-- Coordinate bound from nonnegative mass in a whole block. -/
theorem cube {ι : Type*} [Fintype ι] (x : ι → ℝ) (i : ι)
    (nonneg : ∀ j, 0 ≤ x j) : x i ≤ ∑ j, x j :=
  single_le_sum (fun j _ => nonneg j) (mem_univ i)

/-- When groups contribute equal values to their balance equations,
one may take each group's variables from a different feasible point. -/
theorem recombine {ι : Type*} [Fintype ι] (A B : ι → ℝ) (v : ℝ)
    (contrib : ∀ i, A i = B i) (feas : ∑ i, A i = v) :
    ∑ i, B i = v := by simpa only [contrib] using feas

/-- Internal endpoint contributions of a directed subpath telescope. -/
theorem concatenate (a b c : ℝ) : (a-b)+(b-c)=a-c := by ring

#print axioms coefficient
#print axioms inside
#print axioms cross
#print axioms total
#print axioms cube
#print axioms recombine
#print axioms concatenate

end PricePaths
