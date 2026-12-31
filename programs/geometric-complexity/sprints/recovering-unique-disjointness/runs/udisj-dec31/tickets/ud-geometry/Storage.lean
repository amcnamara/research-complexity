import Mathlib.LinearAlgebra.Eigenspace.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

/- The perturbation step (4) of sparse.md. X indexes matrices, f and g
   are the current and new evaluations, p reads the chosen coordinates.
   The subspace L kills f and contributes to g off those coordinates. -/
namespace Storage
open Module LinearMap
open scoped Classical

variable {P X Y : Type*} [AddCommGroup P] [Module ℝ P] [FiniteDimensional ℝ P]
    [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]
    [AddCommGroup Y] [Module ℝ Y]

private theorem independentSum (U : ℝ → Submodule ℝ P) (h : iSupIndep U)
    (T : Finset ℝ) :
    ∑ t ∈ T, finrank ℝ (U t) = finrank ℝ ((⨆ t ∈ T, U t) : Submodule ℝ P) := by
  induction T using Finset.induction_on with
  | empty =>
    have bot : (⨆ t ∈ (∅ : Finset ℝ), U t) = ⊥ := by
      apply le_bot_iff.mp
      exact iSup_le fun t => iSup_le fun ht => by simp at ht
    rw [Finset.sum_empty, bot, finrank_bot]
  | @insert a S ha ih =>
    have hd : Disjoint (U a) (⨆ t ∈ S, U t) :=
      h.disjoint_biSup (y := (S : Set ℝ)) ha
    rw [Finset.sum_insert ha, ih, Finset.iSup_insert]
    rw [← Submodule.finrank_sup_add_finrank_inf_eq, hd.eq_bot, finrank_bot, add_zero]

theorem oneSmallKernel (B : Module.End ℝ P) (T : Finset ℝ) (hne : T.Nonempty)
    (hnz : ∀ t ∈ T, t ≠ 0) :
    ∃ t ∈ T, T.card * finrank ℝ (ker (LinearMap.id + t • B)) ≤ finrank ℝ P := by
  let U (t : ℝ) := B.eigenspace (-t⁻¹)
  have hi : iSupIndep U := B.eigenspaces_iSupIndep.comp
    (show Function.Injective (fun t : ℝ => -t⁻¹) from fun _ _ e =>
      inv_injective (neg_injective e))
  obtain ⟨t,ht,hm⟩ := Finset.exists_min_image T (fun u => finrank ℝ (U u)) hne
  have sub : ker (LinearMap.id + t • B) ≤ U t := by
    intro x hx
    have h : x + t • B x = 0 := mem_ker.mp hx
    apply Module.End.mem_eigenspace_iff.mpr
    rw [neg_smul, ← smul_neg, ← eq_neg_of_add_eq_zero_right h, inv_smul_smul₀ (hnz _ ht)]
  refine ⟨t,ht,?_⟩
  calc
    _ ≤ T.card * finrank ℝ (U t) := Nat.mul_le_mul_left _ (Submodule.finrank_mono sub)
    _ = ∑ _u ∈ T, finrank ℝ (U t) := by simp
    _ ≤ ∑ u ∈ T, finrank ℝ (U u) := Finset.sum_le_sum hm
    _ ≤ _ := by rw [independentSum U hi T]; exact Submodule.finrank_le _

theorem rankStep (f g : X →ₗ[ℝ] Y) (p : Y →ₗ[ℝ] P) (s : P →ₗ[ℝ] X)
    (sectionEq : ∀ a, p (f (s a)) = a) (L : Submodule ℝ X)
    (hf : ∀ x ∈ L, f x = 0) (hg : ∀ x ∈ L, p (g x) = 0)
    (T : Finset ℝ) (hne : T.Nonempty) (hnz : ∀ t ∈ T, t ≠ 0) :
    ∃ t ∈ T, T.card * (finrank ℝ P + finrank ℝ (L.map g)) ≤
      T.card * finrank ℝ (range (f + t • g)) + finrank ℝ P := by
  let B := p.comp (g.comp s)
  obtain ⟨t, ht, bound⟩ := oneSmallKernel B T hne hnz
  let A : Module.End ℝ P := LinearMap.id + t • B
  let W := range (f + t • g)
  let q := p.domRestrict W
  have reading : range A ≤ range q := by
    rintro _ ⟨a,rfl⟩
    refine ⟨⟨(f + t • g) (s a),⟨s a,rfl⟩⟩,?_⟩
    change p (f (s a) + t • g (s a)) = a + t • p (g (s a))
    rw [map_add, map_smul, sectionEq]
  have extra : L.map g ≤ (ker q).map W.subtype := by
    rintro _ ⟨x,hx,rfl⟩
    have mem : g x ∈ W := by
      refine ⟨t⁻¹ • x, ?_⟩
      rw [map_smul]
      change t⁻¹ • (f x + t • g x) = g x
      rw [hf x hx, zero_add, inv_smul_smul₀ (hnz _ ht)]
    exact ⟨⟨g x,mem⟩,mem_ker.mpr (hg x hx),rfl⟩
  have a := Submodule.finrank_mono reading
  have b := (Submodule.finrank_mono extra).trans (Submodule.finrank_map_le _ _)
  have c := q.finrank_range_add_finrank_ker
  have d := A.finrank_range_add_finrank_ker
  have dim : finrank ℝ P + finrank ℝ (L.map g) ≤ finrank ℝ W + finrank ℝ (ker A) := by
    omega
  refine ⟨t,ht,(Nat.mul_le_mul_left _ dim).trans ?_⟩
  rw [Nat.mul_add]
  exact Nat.add_le_add_left bound _

#print axioms oneSmallKernel
#print axioms rankStep
end Storage
