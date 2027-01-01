import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GrowingClasses

/-- The last positive predecessor scale gives a comparison for every pair. -/
theorem unit {v r d D ξ : ℝ}
    (h : v ≤ r) (hr : r ≤ d) (hd : ξ*d ≤ D) (hp : 0 ≤ ξ) :
    ξ*v ≤ D :=
  (mul_le_mul_of_nonneg_left (h.trans hr) hp).trans hd

theorem descend {ξ d e D E : ℝ} (hx : 0 < ξ) (hd : D ≤ d)
    (he : ξ*e ≤ E) (h : E < ξ*D/2) : e < d/2 := by
  by_contra! hu
  nlinarith [mul_le_mul_of_nonneg_left (show D/2 ≤ e by linarith) hx.le]

/-- The quadratic contribution after changing all counts at the same time. -/
theorem counts {I : Type*} [Fintype I] (q : I → I → ℝ) (sym : ∀ i j, q i j = q j i)
    (m l : I → ℝ) :
    (∑ i, ∑ j, q i j * (m i * m j - l i * l j)) =
      ∑ i, (m i-l i) * ∑ j, q i j * (m j+l j) := by
  let cross := fun i j => q i j * (m i * l j)
  have hc : (∑ i, ∑ j, (cross i j - cross j i)) = 0 := by
    simp only [Finset.sum_sub_distrib]
    rw [Finset.sum_comm]
    exact sub_self _
  rw [← sub_zero (∑ i, (m i-l i)* ∑ j, q i j*(m j+l j)), ← hc,
    ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  dsimp [cross]
  rw [sym j i]
  ring

/-- Decreasing the multipliers of every wrong slot incurs one common amount. -/
theorem deduct {I : Type*} [Fintype I] (r x : I → ℝ) (t : ℝ) :
    (∑ i, (r i-t)*x i) + t*(∑ i, x i) = ∑ i, r i*x i := by
  simp only [sub_mul, Finset.sum_sub_distrib, Finset.mul_sum, sub_add_cancel]

#print axioms unit
#print axioms descend
#print axioms counts
#print axioms deduct
end GrowingClasses
