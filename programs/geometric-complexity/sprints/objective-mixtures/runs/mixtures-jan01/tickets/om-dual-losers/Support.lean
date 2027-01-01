import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactSupport
open Finset

/-- Two products with nonnegative factors suffice for each comparison. -/
theorem twoProducts (u v a b t : ℝ)
    (ha : 0 ≤ a) (ht : 0 ≤ t) (hv : 0 ≤ v)
    (hl : t*a ≤ u) (hr : t*b ≤ v) :
    0 ≤ u-t*a ∧ 0 ≤ t*a ∧ 0 ≤ v-t*b ∧
    0 ≤ (u-t*a)*v ∧ 0 ≤ t*a*(v-t*b) ∧
    u*v-t^2*(a*b) = (u-t*a)*v+t*a*(v-t*b) := by
  refine ⟨sub_nonneg.mpr hl, mul_nonneg ht ha, sub_nonneg.mpr hr,
    mul_nonneg (sub_nonneg.mpr hl) hv,
    mul_nonneg (mul_nonneg ht ha) (sub_nonneg.mpr hr), ?_⟩
  ring

/-- Removing scales from both sides of a shifted comparison.
The same identity in reverse roles restores the values. -/
theorem replaceBoth (d e u v t r : ℝ) :
    d-(r*t^4)*e = (d-t^2*u)+t^2*(u-r*v)+(t^2*r)*(v-t^2*e) := by ring

/-- A finite cone bound chosen on its rays holds on all points. -/
theorem rays {I : Type*} (s : Finset I) (v a b : I → ℝ) (t : ℝ)
    (hv : ∀ i ∈ s, 0 ≤ v i) (h : ∀ i ∈ s, t*b i ≤ a i) :
    t*(∑ i ∈ s, v i * b i) ≤ ∑ i ∈ s, v i * a i := by
  rw [mul_sum]
  exact sum_le_sum fun i hi => by
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (h i hi) (hv i hi)

/-- A support-graph certificate at a negative word forces positive gap. -/
theorem contact (g r gap : ℝ) (h : 0 ≤ g+r*gap) (ht : gap = 0) :
    0 ≤ g := by simpa [ht] using h

/-- Every lower facet which rejects the exterior point and is tight
on the shared wall goes strictly beyond the boundary endpoint. -/
theorem beyond (g h t : ℝ) (hg : g < 0) (he : h < h+t*g) : t < 0 := by
  by_contra hx
  have := mul_nonpos_of_nonneg_of_nonpos (not_lt.mp hx) hg.le
  linarith

/-- Direction of the upper-height inequality at an interior convex mean. -/
theorem upper {I : Type*} (s : Finset I) (p x a : I → ℝ) (h : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (ha : ∀ i ∈ s, x i ≤ a i)
    (tight : (∑ i ∈ s, p i * a i) = h)
    (convex : h ≤ ∑ i ∈ s, p i * x i) :
    h = ∑ i ∈ s, p i * x i := by
  apply le_antisymm convex
  rw [← tight]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (ha i hi) (hp i hi)

#print axioms twoProducts
#print axioms replaceBoth
#print axioms rays
#print axioms contact
#print axioms beyond
#print axioms upper
end ContactSupport
