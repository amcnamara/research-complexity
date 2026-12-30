import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

/-! Relaying all usable blocks across an observation kernel.
A choice x is a single parent's list of child readings, padded by zeros in F.
Its image is the space of requested values including the padding. -/

namespace Repack
open Module Finset

variable {ι X V E F : Type} [Fintype ι] [Nonempty X]
  [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
  [AddCommGroup F] [Module ℝ F] [FiniteDimensional ℝ F]

def residual (p : ι → V →ₗ[ℝ] E) (H : X → E →ₗ[ℝ] F) (s : Finset ι) (x : ι → X) :
    Submodule ℝ V where
  carrier := {v | ∀ i ∈ s, H (x i) (p i v) = 0}
  zero_mem' := by intro i _; simp
  add_mem' := by
    intro u v hu hv i hi
    simp only [map_add, hu i hi, hv i hi, add_zero]
  smul_mem' := by
    intro a v hv i hi
    simp only [map_smul, hv i hi, smul_zero]

/- On each residual projection apply a local packing attaining all of its
output coordinates and losing at most A dimensions to the kernel. The
parent spaces need not admit any motions with disjoint support. -/
omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ F] [Fintype ι] in
theorem select (p : ι → V →ₗ[ℝ] E) (H : X → E →ₗ[ℝ] F) (A : ℕ)
    (pack : ∀ W : Submodule ℝ E, ∃ z : X,
      (∀ y : E, ∃ w ∈ W, H z w = H z y) ∧
      finrank ℝ (W ⊓ LinearMap.ker (H z) : Submodule ℝ E) ≤ A)
    (s : Finset ι) :
    ∃ x : ι → X, (∀ y : ι → E, ∃ v : V, ∀ i ∈ s, H (x i) (p i v) = H (x i) (y i)) ∧
      ∀ i ∈ s, finrank ℝ ((residual p H s x).map (p i)) ≤ A := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ => Classical.arbitrary X, fun _ => ⟨0, by simp⟩, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨x, full, small⟩ := ih
    obtain ⟨z, onto, bound⟩ := pack ((residual p H s x).map (p i))
    let x' := Function.update x i z
    have here : x' i = z := Function.update_self _ _ _
    have old (j) (hj : j ∈ s) : x' j = x j :=
      Function.update_of_ne (show j ≠ i from fun eq => hi (eq ▸ hj)) _ _
    have sub : residual p H (insert i s) x' ≤ residual p H s x := by
      intro v hv j hj
      rw [← old j hj]
      exact hv j (mem_insert_of_mem hj)
    refine ⟨x', ?_, ?_⟩
    · intro y
      obtain ⟨v, hv⟩ := full y
      obtain ⟨w, ⟨u, hu, rfl⟩, hw⟩ := onto (y i - p i v)
      refine ⟨v + u, ?_⟩
      intro j hj
      rcases mem_insert.mp hj with rfl | h
      · rw [here, map_add, map_add, hw, map_sub, add_sub_cancel]
      · rw [old j h, map_add, map_add, hu j h, add_zero, hv j h]
    · intro j hj
      rcases mem_insert.mp hj with rfl | h
      · refine le_trans (Submodule.finrank_mono ?_) bound
        rintro _ ⟨v, hv, rfl⟩
        refine ⟨⟨v, sub hv, rfl⟩, ?_⟩
        change H z (p j v) = 0
        rw [← here]
        exact hv _ (mem_insert_self _ _)
      · exact (Submodule.finrank_mono (Submodule.map_mono sub)).trans (small j h)

/- A joint kernel with small residual in every projection is small. -/
omit [Nonempty X] [FiniteDimensional ℝ F] [FiniteDimensional ℝ E] in
theorem loss (p : ι → V →ₗ[ℝ] E) (sep : ∀ v w, (∀ i, p i v = p i w) → v = w)
    (Q : V →ₗ[ℝ] F) (A : ℕ)
    (small : ∀ i, finrank ℝ ((LinearMap.ker Q).map (p i)) ≤ A) :
    finrank ℝ V ≤ finrank ℝ (LinearMap.range Q) + Fintype.card ι * A := by
  let f : LinearMap.ker Q →ₗ[ℝ] (∀ i, (LinearMap.ker Q).map (p i)) :=
    LinearMap.pi fun i => ((p i).comp (LinearMap.ker Q).subtype).codRestrict
      ((LinearMap.ker Q).map (p i)) (fun v => ⟨v, v.property, rfl⟩)
  have inj : Function.Injective f := by
    intro v w e
    exact Subtype.ext (sep v w fun i => congrArg Subtype.val (congrFun e i))
  have b := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi_fintype] at b
  have dim := Q.finrank_range_add_finrank_ker
  have total : finrank ℝ (LinearMap.ker Q) ≤ Fintype.card ι * A :=
    b.trans (by simpa using sum_le_sum (s := univ) (fun i _ => small i))
  omega

#print axioms select
#print axioms loss
end Repack
