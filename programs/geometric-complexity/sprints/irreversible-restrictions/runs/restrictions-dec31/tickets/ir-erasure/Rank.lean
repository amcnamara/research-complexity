import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Order.BigOperators.Group.Finset

open Module Finset
namespace CommonErasure

variable {U V W X Y : Type}
    [AddCommGroup U] [Module ℝ U] [FiniteDimensional ℝ U]
    [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]
    [AddCommGroup X] [Module ℝ X]
    [AddCommGroup Y] [Module ℝ Y] [FiniteDimensional ℝ Y]

/-- A rank loss of at most h for killing the common contribution.
    The coordinate tests can be the evaluations at an affine frame. -/
theorem frame {I : Type} [Fintype I]
    (C : U →ₗ[ℝ] V) (R : I → U →ₗ[ℝ] W)
    (inj : ∀ x, (∀ i, R i x = 0) → x = 0)
    (r h : ℕ) (low : finrank ℝ (LinearMap.range C) ≤ h)
    (bounds : ∀ i, finrank ℝ ((LinearMap.ker C).map (R i)) ≤ r) :
    finrank ℝ U ≤ h + Fintype.card I * r := by
  let K := LinearMap.ker C
  let S := fun i => K.map (R i)
  let L : K →ₗ[ℝ] (∀ i, S i) := {
    toFun := fun x i => ⟨R i x, ⟨x, x.property, rfl⟩⟩
    map_add' := by intros; ext; simp
    map_smul' := by intros; ext; simp }
  have hL : Function.Injective L := by
    intro x y e
    apply Subtype.ext
    apply sub_eq_zero.mp
    apply inj
    intro i
    rw [map_sub]
    exact sub_eq_zero.mpr (congrArg Subtype.val (congrFun e i))
  have dim := LinearMap.finrank_le_finrank_of_injective hL
  rw [Module.finrank_pi_fintype] at dim
  have sum := sum_le_sum (s := univ) (fun i _ => bounds i)
  rw [sum_const, card_univ, smul_eq_mul] at sum
  have rank : finrank ℝ K ≤ Fintype.card I * r := le_trans dim sum
  have := C.finrank_range_add_finrank_ker
  unfold K at rank
  omega

/-- Common effects are killed before counting ranks. The innovation
    term is allowed to be different on every trial. -/
theorem charge (C : V →ₗ[ℝ] W) (L : W →ₗ[ℝ] X)
    (R F Z : Y →ₗ[ℝ] W) (T : Y →ₗ[ℝ] V)
    (identity : ∀ y, R y = F y + C (T y) + Z y)
    (kill : ∀ v, L (C v) = 0) :
    finrank ℝ (LinearMap.range (L.comp R)) ≤
      finrank ℝ (LinearMap.range F) + finrank ℝ (LinearMap.range (L.comp Z)) := by
  let A := LinearMap.range (L.comp F)
  let B := LinearMap.range (L.comp Z)
  have inc : LinearMap.range (L.comp R) ≤ A ⊔ B := by
    rintro _ ⟨y, rfl⟩
    simp only [LinearMap.comp_apply, identity, map_add, kill, add_zero]
    exact Submodule.mem_sup.mpr ⟨_, ⟨y, rfl⟩, _, ⟨y, rfl⟩, rfl⟩
  have low := Submodule.finrank_mono inc
  have eq := Submodule.finrank_sup_add_finrank_inf_eq A B
  have lim : finrank ℝ A ≤ finrank ℝ (LinearMap.range F) := by
    unfold A
    rw [LinearMap.range_comp]
    exact Submodule.finrank_map_le _ _
  unfold B at eq low
  omega

#print axioms frame
#print axioms charge
end CommonErasure
