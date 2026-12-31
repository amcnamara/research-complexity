import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Translate a point of the lifted child to the origin and work in the
direction space X of the lifted parent. L gives the slack differentials
and s the starting slacks. The last price is maximal at zero, and the
readings are constant on its maximizing set. Factor their differentials
through the rows J becoming tight now, with one map valid for all of X.
-/

namespace ResidualCheck
open Finset
variable {B X Y : Type*} [Fintype B]
  [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

theorem readings (s : B → ℝ) (L : X →ₗ[ℝ] (B → ℝ)) (J : Finset B)
    (price : X →ₗ[ℝ] ℝ) (C : X →ₗ[ℝ] Y)
    (hs : ∀ i, 0 ≤ s i)
    (old : ∀ i, s i = 0 → i ∉ J → ∀ v, L v i = 0)
    (optimal : ∀ v, (∀ i, 0 ≤ s i + L v i) → price v ≤ 0)
    (constant : ∀ v, (∀ i, 0 ≤ s i + L v i) → price v = 0 → C v = 0) :
    ∃ A : (↥J → ℝ) →ₗ[ℝ] Y, ∀ v, A (fun i : ↥J => L v i.val) = C v := by
  classical
  let T := (LinearMap.funLeft ℝ ℝ (fun i : ↥J => i.val)).comp L
  have small (v : X) (hv : ∀ i, |L v i| ≤ s i) : C v = 0 := by
    have plus (i : B) := neg_le_iff_add_nonneg'.mp (abs_le.mp (hv i)).1
    have minus (i : B) : 0 ≤ s i + L (-v) i := by
      rw [map_neg, Pi.neg_apply, ← sub_eq_add_neg]
      exact sub_nonneg.mpr (abs_le.mp (hv i)).2
    refine constant v plus (le_antisymm (optimal v plus) ?_)
    simpa using optimal (-v) minus
  have ker : LinearMap.ker T ≤ LinearMap.ker C := by
    intro v hv
    have ht := LinearMap.mem_ker.mp hv
    let w (i : B) := |L v i| / s i
    let D := 1 + ∑ i, w i
    have hw (i : B) : 0 ≤ w i := div_nonneg (abs_nonneg _) (hs i)
    have hd : 0 < D := add_pos_of_pos_of_nonneg one_pos (sum_nonneg fun i _ => hw i)
    have localZero : C (D⁻¹ • v) = 0 := by
      apply small
      intro i
      rw [map_smul, Pi.smul_apply, smul_eq_mul, abs_mul, abs_of_pos (inv_pos.mpr hd),
        inv_mul_le_iff₀ hd]
      rcases (hs i).eq_or_lt with hi | hi
      · have hz : L v i = 0 := by
          by_cases hij : i ∈ J
          · exact congrFun ht ⟨i, hij⟩
          · exact old i hi.symm hij v
        rw [hz, ← hi, mul_zero, abs_zero]
      · apply (div_le_iff₀ hi).mp
        have bound : w i ≤ ∑ j, w j := single_le_sum (fun j _ => hw j) (mem_univ i)
        exact bound.trans (le_add_of_nonneg_left zero_le_one)
    rw [map_smul] at localZero
    exact LinearMap.mem_ker.mpr ((smul_eq_zero.mp localZero).resolve_left
      (ne_of_gt (inv_pos.mpr hd)))
  let g := (T.ker.liftQ C ker).comp T.quotKerEquivRange.symm.toLinearMap
  obtain ⟨A, hA⟩ := g.exists_extend
  refine ⟨A, fun v => ?_⟩
  have h := DFunLike.congr_fun hA (T.rangeRestrict v)
  change A (T v) = T.ker.liftQ C ker (T.quotKerEquivRange.symm ⟨T v, _⟩) at h
  rw [LinearMap.quotKerEquivRange_symm_apply_image] at h
  exact h

#print axioms ResidualCheck.readings

end ResidualCheck
