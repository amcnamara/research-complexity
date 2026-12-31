import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite inequalities for the lower bound on covering defective prices.
    The passage to the dual cone and the choice of directions are by hand. -/

namespace MatrixRays
open Finset
noncomputable section

/-- A rounded row has norm at most two. A test point has norm at most one.
    In each coordinate only the rounded level and that coordinate are needed. -/
theorem levels {I : Type} [Fintype I] (g z : I → ℝ)
    (hg : ∑ i, g i ^ 2 ≤ 4) (hz : ∑ i, z i ^ 2 ≤ 1) :
    0 ≤ (4 - ∑ i, g i ^ 2) / 8 ∧
    0 ≤ (1 - ∑ i, z i ^ 2) / 2 ∧
    (∀ i, 0 ≤ (g i - 2 * z i) ^ 2 / 8) ∧
    1 - (∑ i, g i * z i) / 2 =
      (4 - ∑ i, g i ^ 2) / 8 + (1 - ∑ i, z i ^ 2) / 2 +
      ∑ i, (g i - 2 * z i) ^ 2 / 8 := by
  refine ⟨by linarith, by linarith, fun i => ?_, ?_⟩
  · exact div_nonneg (sq_nonneg _) (by norm_num)
  · have expand (i : I) : (g i - 2 * z i) ^ 2 / 8 =
        g i ^ 2 * (1/8) + z i ^ 2 * (1/2) - (g i * z i) * (1/2) := by ring
    simp_rw [expand, sum_sub_distrib, sum_add_distrib, ← sum_mul]
    ring

/-- If a price is bad at a nearby hard column, the guard forces it close to
    the space of block readings. The angle with each proposed space then
    gives the separation. Here s is the square root of the codimension fraction. -/
theorem escape (s radius normPrice tangent compressed distance budget defect : ℝ)
    (hs : 0 < s) (hs1 : s ≤ 1) (hr : 0 < radius) (hp : 0 < normPrice)
    (guard : radius / 2 * tangent ≤ budget)
    (failure : budget < defect)
    (size : defect ≤ (radius * s / 32) * normPrice)
    (triangle : normPrice ≤ compressed + tangent)
    (far : s / 2 * compressed ≤ distance + tangent) :
    s / 4 * normPrice < distance := by
  have tiny : tangent < s / 16 * normPrice := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ radius by exact hr.le)
    linarith
  have h := mul_le_mul_of_nonneg_left triangle hs.le
  nlinarith [mul_le_mul_of_nonneg_left tiny.le hs.le,
    mul_nonneg (sub_nonneg.mpr hs1) (mul_nonneg hs.le hp.le), mul_pos hs hp]

/-- A ray with negative word slack loses the same positive amount or more
    on every translation. It cannot be covered by any true row's support. -/
theorem missing {I : Type} [Fintype I] (v u a b : I → ℝ)
    (hv : ∀ i, 0 ≤ v i) (hu : ∀ i, 0 ≤ u i)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (bad : ∑ i, v i * (b i - a i) < 0)
    (tight : ∑ i, u i * a i = 0) :
    ∃ i, 0 < v i ∧ 0 < a i ∧ u i = 0 := by
  have cost : 0 < ∑ i, v i * a i := by
    simp_rw [mul_sub, sum_sub_distrib] at bad
    exact lt_of_le_of_lt (sum_nonneg fun i _ => mul_nonneg (hv i) (hb i))
      (sub_neg.mp bad)
  have some : ∃ i, 0 < v i * a i := by
    by_contra h
    apply (not_le.mpr cost)
    exact sum_nonpos fun i _ => not_lt.mp fun hi => h ⟨i, hi⟩
  obtain ⟨i, hi⟩ := some
  have vp : 0 < v i := lt_of_le_of_ne (hv i) (fun eq => by
    rw [← eq, zero_mul] at hi
    exact lt_irrefl _ hi)
  have ap : 0 < a i := lt_of_le_of_ne (ha i) (fun eq => by
    rw [← eq, mul_zero] at hi
    exact lt_irrefl _ hi)
  refine ⟨i, vp, ap, ?_⟩
  have le := single_le_sum (f := fun j => u j * a j)
    (fun j _ => mul_nonneg (hu j) (ha j)) (mem_univ i)
  rw [tight] at le
  exact le_antisymm (nonpos_of_mul_nonpos_left le ap) (hu i)

#print axioms levels
#print axioms escape
#print axioms missing

end
end MatrixRays
