import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactPolar

/-- One extra nonnegative row product changes actual deficits into
slacks at a prescribed upper level. The linear test has value -g/D. -/
theorem slack (h D g z : ℝ) (bound : h ≤ 1) (pos : 0 < D)
    (col : D*z = -g) (opt : z ≤ h) :
    0 ≤ D*(1-h) ∧ 0 ≤ D*(h-z) ∧ D*(1-h)+D*(h-z) = D+g := by
  refine ⟨mul_nonneg pos.le (sub_nonneg.mpr bound),
    mul_nonneg pos.le (sub_nonneg.mpr opt), ?_⟩
  linarith

/-- A single restricted square yields the two required prescribed levels. -/
theorem squarePattern {ι : Type*} [Fintype ι] (b x v : ι → ℝ)
    (D : ℝ) (h : ∑ i, v i = 1-∑ i, b i*x i) :
    (∑ i, b i*x i = 0 → D+(∑ i, v i)^2 = D+1) ∧
    (∑ i, b i*x i = 1 → D+(∑ i, v i)^2 = D) := by
  constructor <;> intro a <;> rw [h, a] <;> ring

/-- Variational lower bound on the Gram form from diagonal size and error. -/
theorem gramFloor (r p s diag err : ℝ)
    (hs : 0 ≤ s) (hd : (r-p)*s ≤ diag)
    (he : -(p*s) ≤ err) (gap : 4*p ≤ r) :
    (r/2)*s ≤ diag + err := by
  nlinarith [mul_le_mul_of_nonneg_right gap hs]

/-- On the image of the projected block matrix, the inverse system
gives the energy estimate by Cauchy-Schwarz. -/
theorem energy (c E z Y : ℝ)
    (hc : 0 < c) (he : 0 ≤ E) (hz : c*z ≤ E)
    (hy : 0 ≤ Y) (cs : E^2 ≤ z*Y) :
    c*E ≤ Y := by
  rcases eq_or_lt_of_le he with h|h
  · rw [← h, mul_zero]
    exact hy
  apply le_of_mul_le_mul_right _ h
  nlinarith [mul_le_mul_of_nonneg_left cs hc.le,
    mul_le_mul_of_nonneg_right hz hy]

/-- The exterior contribution at a pushed pyramid point is controlled
independently of the positive contribution. -/
theorem side (scale t inside apex : ℝ)
    (hs : 0 ≤ scale) (hs' : scale ≤ 2) (ht' : t ≤ 1)
    (hi : 0 ≤ inside) (ha : 0 ≤ apex) :
    -(2*apex) ≤ scale*((1-t)*inside - t*apex) := by
  have a := mul_nonneg hs (mul_nonneg (sub_nonneg.mpr ht') hi)
  have b := mul_le_mul_of_nonneg_left ht' hs
  linarith [mul_le_mul_of_nonneg_right (show scale*t ≤ 2 by linarith) ha]

/-- Restrictions on common directions survive intersections of caps. -/
theorem compare (j q h : ℝ) (hq : q ≤ h) (hj : h ≤ j) : 0 ≤ j-q :=
  sub_nonneg.mpr (hq.trans hj)

#print axioms slack
#print axioms squarePattern
#print axioms gramFloor
#print axioms energy
#print axioms side
#print axioms compare

end ContactPolar
