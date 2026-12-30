import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/- The anchors are linear maps from the still available column space
   into the current quotient. Projection P i kills earlier anchors.
   It can take values in the same space by choosing complements. -/
namespace SignedBlocks
open Module LinearMap
variable {X Y : Type*} [AddCommGroup X] [Module ℝ X]
  [AddCommGroup Y] [Module ℝ Y] [FiniteDimensional ℝ Y]

theorem rankDiff (f g : X →ₗ[ℝ] Y) :
    finrank ℝ (range (f - g)) ≤ finrank ℝ (range f) + finrank ℝ (range g) := by
  have inc : range (f - g) ≤ range f ⊔ range g := by
    rintro _ ⟨x, rfl⟩
    exact (range f ⊔ range g).sub_mem
      ((show range f ≤ range f ⊔ range g from le_sup_left) ⟨x, rfl⟩)
      ((show range g ≤ range f ⊔ range g from le_sup_right) ⟨x, rfl⟩)
  refine (Submodule.finrank_mono inc).trans ?_
  exact (Nat.le_add_right _ _).trans_eq
    (Submodule.finrank_sup_add_finrank_inf_eq (range f) (range g))

variable {n : ℕ}

/-- One affine family has at most one low-rank coefficient vector.
    Neither the offset nor the other stars have to be generic. -/
theorem uniqueLow (A : Fin n → X →ₗ[ℝ] Y) (P : Fin n → Y →ₗ[ℝ] Y)
    (kill : ∀ i j, j < i → (P i).comp (A j) = 0)
    (k : ℕ) (big : ∀ i, 2*k ≤ finrank ℝ (range ((P i).comp (A i))))
    (C : X →ₗ[ℝ] Y) (x y : Fin n → ℝ)
    (hx : finrank ℝ (range (C + ∑ i, x i • A i)) < k)
    (hy : finrank ℝ (range (C + ∑ i, y i • A i)) < k) : x = y := by
  classical
  by_contra ne
  let S := Finset.univ.filter (fun i => x i ≠ y i)
  have hs : S.Nonempty := by
    obtain ⟨j,hj⟩ := Function.ne_iff.mp ne
    exact ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ j, hj⟩⟩
  let m := S.max' hs
  have hm : x m ≠ y m := (Finset.mem_filter.mp (S.max'_mem hs)).2
  let f := C + ∑ i, x i • A i
  let g := C + ∑ i, y i • A i
  have eq : (P m).comp (f-g) = (x m - y m) • (P m).comp (A m) := by
    ext z
    simp only [f, g, LinearMap.comp_apply, LinearMap.sub_apply, add_apply,
      add_sub_add_left_eq_sub, LinearMap.sum_apply, LinearMap.smul_apply,
      ← Finset.sum_sub_distrib, ← sub_smul, map_sum, map_smul]
    rw [Finset.sum_eq_single m]
    · intro j _ hj
      by_cases h : x j = y j
      · simp [h]
      have le : j ≤ m := Finset.le_max' S j
        (Finset.mem_filter.mpr ⟨Finset.mem_univ j,h⟩)
      have hz := LinearMap.congr_fun (kill m j (lt_of_le_of_ne le hj)) z
      simp [LinearMap.comp_apply] at hz
      simp [hz]
    · simp
  have le : finrank ℝ (range ((P m).comp (f-g))) ≤ finrank ℝ (range (f-g)) := by
    rw [LinearMap.range_comp]
    exact Submodule.finrank_map_le _ _
  rw [eq, LinearMap.range_smul _ _ (sub_ne_zero.mpr hm)] at le
  have h := (big m).trans (le.trans (rankDiff f g))
  change finrank ℝ (range f) < k at hx
  change finrank ℝ (range g) < k at hy
  omega

#print axioms rankDiff
#print axioms uniqueLow
end SignedBlocks
