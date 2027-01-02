import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CanonicalCriterion

/-- The determinant ratio for replacing one of m selected rows.
    A selected leverage a no greater than t/m suffices. -/
theorem leverage (a b c r : ℝ) (hb : 0 ≤ b)
    (ha : a*(1+2*r^2) ≤ 1)
    (hs : (1-a)*(1+b)+c^2 ≤ 1) :
    2*r^2*b ≤ 1 := by
  have h : (1-a)*b ≤ a := by nlinarith [sq_nonneg c]
  have h1 : 2*r^2 ≤ (1+2*r^2)*(1-a) := by linarith
  have h2 := mul_le_mul_of_nonneg_right h1 hb
  have h3 := mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 1+2*r^2)
  nlinarith

/-- Accumulating the lower factors in the tree of two dimensional
    approximations loses at most the sum of their deficits. -/
theorem tree (I : List ℝ) (h : ∀ x ∈ I, 0 ≤ x ∧ x ≤ 1) :
    1-I.sum ≤ (I.map fun x => 1-x).prod := by
  induction I with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ y ∈ xs, 0 ≤ y ∧ y ≤ 1 := fun y hy =>
      h y (by simp [hy])
    have hn := List.sum_nonneg (fun y hy => (ht y hy).1)
    have hmul := mul_le_mul_of_nonneg_left (ih ht) (sub_nonneg.mpr hx.2)
    simp only [List.sum_cons, List.map_cons, List.prod_cons]
    nlinarith [mul_nonneg hx.1 hn]

/-- Lower and upper radii leave room for the tree approximation. -/
theorem radius (x y : ℝ) (hx : 0 ≤ x)
    (hi : 2*x^2 ≤ 1) (ho : 5*y/6 ≤ 3/4) :
    x ≤ 3/4 ∧ y ≤ 9/10 := by
  constructor
  · nlinarith
  · linarith

/-- A common system of row coordinates remains nonnegative under
    a retained signed combination against every nonnegative column. -/
theorem readout {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (w : ι → ℝ) (f : ι → κ → ℝ) (b : κ → ℝ)
    (h : ∀ j ∈ J, 0 ≤ ∑ i ∈ I, w i * f i j)
    (hb : ∀ j ∈ J, 0 ≤ b j) :
    0 ≤ ∑ i ∈ I, w i * ∑ j ∈ J, f i j * b j := by
  simp only [mul_sum, ← mul_assoc]
  rw [sum_comm]
  exact sum_nonneg (fun j hj => by
    rw [← sum_mul]
    exact mul_nonneg (h j hj) (hb j hj))

/-- Exact scale for the local error certificate. -/
theorem restore (value cost err target proposed : ℝ)
    (hp : 0 ≤ value) (he : value = cost-proposed+err)
    (hb : err ≤ proposed-target) : target ≤ cost := by linarith

#print axioms leverage
#print axioms tree
#print axioms radius
#print axioms readout
#print axioms restore
end CanonicalCriterion
