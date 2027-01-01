import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar checks for the fixed-scale planar comparison.
The determinant norm and the choice of a minimizer are hypotheses in this file. -/
namespace PlanarCost
open Finset

/-- The comparison at a root keeps the limiting shift positive. -/
theorem perturb (eta p u penalty ref cost : ℝ)
    (he : 0 < eta) (hp : 0 ≤ p) (hz : 0 ≤ penalty)
    (h : p - eta*u + eta^2*penalty ≤ 0 - eta*ref + eta^2*cost) :
    ref - eta*cost ≤ u ∧ p ≤ eta*(u-ref) + eta^2*cost := by
  have e : 0 ≤ eta^2*penalty := mul_nonneg (sq_nonneg _) hz
  constructor
  · apply le_of_mul_le_mul_left _ he
    nlinarith
  · nlinarith

/-- A positive root survives at inverse coefficient norm.
The initial zero coefficients have been removed. -/
theorem normBound {I : Type} [Fintype I] (a : ℝ) (c pow : I → ℝ) (u H : ℝ)
    (hu : 0 ≤ u) (ha : 1 ≤ |a|)
    (hc : ∑ i, |c i| ≤ H) (he : a + ∑ i, c i * pow i = 0)
    (hp : ∀ i, |pow i| ≤ u) : 1 ≤ H*u := by
  have heq : a = -(∑ i, c i * pow i) := by linarith
  calc
    1 ≤ |a| := ha
    _ = |∑ i, c i * pow i| := by rw [heq, abs_neg]
    _ ≤ ∑ i, |c i * pow i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |c i| * u := by
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hp i) (abs_nonneg _)
    _ ≤ H*u := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right hc hu

theorem scale (h d u H : ℝ) (hu : 1 ≤ H*u) :
    H^2*d - 1 = H^2*(h-u^2) + H^2*(d-h) + ((H*u)^2-1) ∧
      0 ≤ (H*u)^2-1 := by
  constructor
  · ring
  · nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ H*u+1 by linarith)]

/-- Reverse payment on each orientation rectangle. -/
theorem reverseCharge (a b l : ℝ) (hb : 0 ≤ b) (hl : 0 ≤ l)
    (ha : a ≤ l) (hc : b ≤ l) :
    l^2 - a*b = (l-a)*b+l*(l-b) ∧ 0 ≤ (l-a)*b ∧ 0 ≤ l*(l-b) :=
  ⟨by ring, mul_nonneg (sub_nonneg.mpr ha) hb, mul_nonneg hl (sub_nonneg.mpr hc)⟩

/-- The same sign choice carries both coordinates of a reflected point. -/
theorem mirror (c x y : ℝ) (s : Bool) :
    (if s then c+x else -(c+x))^2 - (c^2 + 2*c*x + y) = x^2-y := by
  cases s <;> simp <;> ring

/-- The elementary determinant giving ordinary rank three. -/
theorem area (x y z : ℝ) :
    x*(y^2-z^2) + y*(z^2-x^2) + z*(x^2-y^2) =
      (y-x)*(z-x)*(z-y) := by ring

#print axioms perturb
#print axioms normBound
#print axioms scale
#print axioms reverseCharge
#print axioms mirror
#print axioms area
end PlanarCost
