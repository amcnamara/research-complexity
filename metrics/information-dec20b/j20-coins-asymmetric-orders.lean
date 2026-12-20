import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SplitOrders

/-- Two successive squared norm losses from incompatible projections.
The moment cap 1/2 gives factor 3/4. -/
theorem adjacent (a b z t v : ℝ)
    (first : z ≤ 1 - 3/4*a^2)
    (second : t^2 ≤ z - 3/4*b^2)
    (comm : v/2 ≤ a+b)
    (contract : t^2 ≤ v^2) (hv : 0 ≤ v) :
    35*t^2 ≤ 32 := by
  have huv : 0 ≤ a+b := by linarith
  have h : 0 ≤ (a+b-v/2)*(a+b+v/2) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith [sq_nonneg (a-b)]

theorem trim (mass target : ℝ) (high : 2*target < mass) :
    mass ≤ 2*(mass-target) := by linarith

theorem product (u v a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hv : 0 ≤ v) (left : u*b ≤ 2*a)
    (right : v*a ≤ 2*b) : u*v ≤ 4 := by
  have h := mul_le_mul left right (mul_nonneg hv ha.le) (by linarith : 0 ≤ 2*a)
  apply le_of_mul_le_mul_right _ (mul_pos ha hb)
  linarith

theorem margin (err r : ℝ) (budget : err ≤ 1/1280)
    (test : 1/64 ≤ 10*err+2*r) : 1/256 ≤ r := by linarith

#print axioms adjacent
#print axioms trim
#print axioms product
#print axioms margin
end SplitOrders
