import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace MixedProduct
open Finset Module

/-- Pointwise (7). L is the left interpolation sum at x, Q the right
evaluation of the interpolant at y. G is affine on the left and H on
the right. The chosen interpolation rows and columns vanish on F. -/
theorem rare {X Y : Type*} (F G H : X → Y → ℝ) (u : X → ℝ) (v : Y → ℝ)
    (x : X) (y : Y) (A : Finset X) (c : X → ℝ) (Q : (Y → ℝ) →ₗ[ℝ] ℝ)
    (full : ∀ i j, F i j = G i j + H i j + u i * v j)
    (zeroLeft : ∀ i ∈ A, ∀ j, F i j = 0) (zeroRight : Q (F x) = 0)
    (left : ∀ j, G x j = ∑ i ∈ A, c i * G i j)
    (right : ∀ i, Q (H i) = H i y) :
    F x y = (u x - ∑ i ∈ A, c i * u i) * (v y - Q v) := by
  let t := u x - ∑ i ∈ A, c i * u i
  have expand : F x = H x - (∑ i ∈ A, c i • H i) + t • v := by
    funext j
    have eq : ∑ i ∈ A, c i * G i j =
        ∑ i ∈ A, (- (c i * H i j) - (c i * u i) * v j) := by
      refine sum_congr rfl ?_
      intro i hi
      have h := full i j
      rw [zeroLeft i hi j] at h
      linear_combination - c i * h
    simp only [Pi.add_apply, Pi.sub_apply, sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [full, left, eq, sum_sub_distrib, sum_neg_distrib, ← sum_mul]
    unfold t
    ring
  rw [expand, map_add, map_sub, map_sum, map_smul, right] at zeroRight
  simp only [map_smul, right, smul_eq_mul] at zeroRight
  rw [expand]
  simp only [Pi.add_apply, Pi.sub_apply, sum_apply, Pi.smul_apply, smul_eq_mul]
  change _ = t * (v y - Q v)
  linarith

/-- The active decoder rows are relations on the active opposite
factors. W includes the nonzero diagonal multipliers on this cut. -/
theorem activeNullity {I D V : Type*} [Fintype I] [AddCommGroup D] [Module ℝ D]
    [AddCommGroup V] [Module ℝ V]
    (W : D →ₗ[ℝ] (I → ℝ)) (G : (I → ℝ) →ₗ[ℝ] V)
    (annihilate : ∀ d, G (W d) = 0) :
    finrank ℝ (LinearMap.range W) + finrank ℝ (LinearMap.range G) ≤
      Fintype.card I := by
  have h : LinearMap.range W ≤ LinearMap.ker G := by
    rintro _ ⟨d, rfl⟩
    exact annihilate d
  have rank := G.finrank_range_add_finrank_ker
  rw [Module.finrank_pi] at rank
  have := Submodule.finrank_mono h
  omega

/-- Weighted incidence calculation (19)-(20), permitting unused
coordinates and arbitrary real weights provided the weights are nonnegative. -/
theorem twoBanks {I L : Type*} [Fintype I] [Fintype L] [DecidableEq L]
    (D : I → Finset L) (a : L → ℝ) (b : I → ℝ) (good : Finset L)
    (ha : ∀ l, 0 ≤ a l) (hb : ∀ i, 0 ≤ b i)
    (u v : ℝ) (hv : 0 ≤ v) (left : u ≤ ∑ l ∈ good, a l)
    (right : ∀ l ∈ good, v ≤ ∑ i : I, if l ∈ D i then b i else 0) :
    u * v ≤ ∑ i : I, ∑ l ∈ D i, a l * b i := by
  calc
    _ ≤ (∑ l ∈ good, a l) * v := mul_le_mul_of_nonneg_right left hv
    _ = ∑ l ∈ good, a l * v := sum_mul _ _ _
    _ ≤ ∑ l ∈ good, a l * ∑ i : I, if l ∈ D i then b i else 0 :=
      sum_le_sum fun l hl => mul_le_mul_of_nonneg_left (right l hl) (ha l)
    _ ≤ ∑ l : L, a l * ∑ i : I, if l ∈ D i then b i else 0 := by
      apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
      intro l _ _
      exact mul_nonneg (ha l) (sum_nonneg fun i _ => ite_nonneg (hb i) le_rfl)
    _ = _ := by
      simp only [mul_sum, mul_ite, mul_zero]
      rw [sum_comm]
      refine sum_congr rfl ?_
      intro i _
      rw [← sum_filter]
      simp

#print axioms rare
#print axioms activeNullity
#print axioms twoBanks

end MixedProduct
