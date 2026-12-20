import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TupleLift
open Finset

/-- Partial sums of (11), with f n the coefficient at scale 2^(-n). -/
theorem triangle (f : ℕ → ℝ) (b q : ℝ) (h : b*q = 1) (n : ℕ) :
    f 0 + ∑ i ∈ range n, b^(i+1)*(f (i+1) - q*f i) = b^n*f n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ← add_assoc, ih, pow_succ]
    have h' := congrArg (fun z => b^n * f n * z) h
    change b^n * f n * (b*q) = b^n * f n * 1 at h'
    linarith

/-- Both branch consumptions for one difference H. -/
theorem consume (t v w : ℝ) :
    t*v + (1-t)*w - ((2*t)*v + (1-2*t)*w)/2 = w/2 := by ring

/-- Derivative at zero of a cubic via equispaced nodes. -/
theorem three (a b c d : ℝ) :
    let p := fun t : ℝ => a+b*t+c*t^2+d*t^3;
    -11/2*p 0 + 9*p (1/3) - 9/2*p (2/3) + p 1 = b := by
  dsimp
  ring

/-- Second difference of a contaminated affine experiment against
a statistic bounded on every mixture atom. -/
theorem obstruction (x y e u r : ℝ) (he : 0 ≤ e) (h : e ≤ 1)
    (hx : u ≤ x) (hy : -4 ≤ y) (hr : (1-e)*x + e*y ≤ 8*r) :
    (1-e)*u ≤ 4*e + 8*r := by
  linarith [mul_le_mul_of_nonneg_left hx (sub_nonneg.mpr h),
    mul_le_mul_of_nonneg_left hy he]

#print axioms triangle
#print axioms consume
#print axioms three
#print axioms obstruction
end TupleLift
