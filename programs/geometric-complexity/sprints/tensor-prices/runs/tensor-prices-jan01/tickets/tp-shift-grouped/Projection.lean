import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.Dimension.Constructions

/- The common test-column lemma of projection.md. -/
open Filter Topology Module
namespace Projected
noncomputable section

variable {U E : Type} [AddCommGroup U] [Module ℝ U] [FiniteDimensional ℝ U]
    [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The first conclusion of the Flanders-Atkinson lemma, over the reals. -/
theorem tangent (P Q : U →ₗ[ℝ] E)
    (maximal : ∀ t : ℝ, finrank ℝ (LinearMap.range (P+t • Q)) ≤
        finrank ℝ (LinearMap.range P))
    (u : U) (hu : P u = 0) : Q u ∈ LinearMap.range P := by
  classical
  by_contra out
  let d := finrank ℝ (LinearMap.range P)
  let b := Module.finBasis ℝ (LinearMap.range P)
  choose v hv using fun i : Fin d => LinearMap.mem_range.mp (b i).property
  let f : ℝ → Option (Fin d) → E := fun t i => match i with
    | none => Q u
    | some j => (P+t • Q) (v j)
  have eb : f 0 ∘ some = (LinearMap.range P).subtype ∘ b := by
    ext i
    simp [f, hv]
  have ind : LinearIndependent ℝ (f 0) := by
    rw [linearIndependent_option, eb]
    refine ⟨b.linearIndependent.map' _ (Submodule.ker_subtype _), fun h => out ?_⟩
    exact (Submodule.span_le.mpr (show
      Set.range ((LinearMap.range P).subtype ∘ b) ⊆ LinearMap.range P from by
        rintro _ ⟨i,rfl⟩
        exact (b i).property)) h
  have cf : Continuous f := by
    apply continuous_pi
    rintro (_ | i)
    · exact continuous_const
    · simp only [f, LinearMap.add_apply, LinearMap.smul_apply]
      exact continuous_const.add (continuous_id.smul continuous_const)
  have ev : ∀ᶠ t in 𝓝[≠] (0:ℝ), LinearIndependent ℝ (f t) :=
    (cf.continuousAt.eventually ind.eventually).filter_mono nhdsWithin_le_nhds
  obtain ⟨t, ht, hne⟩ := (ev.and eventually_mem_nhdsWithin).exists
  change t ≠ 0 at hne
  have mem (i) : f t i ∈ LinearMap.range (P+t • Q) := by
    cases i with
    | some j => exact LinearMap.mem_range.mpr ⟨v j,rfl⟩
    | none =>
      refine LinearMap.mem_range.mpr ⟨t⁻¹ • u, ?_⟩
      simp [f, hu, smul_smul, hne]
  let g : Option (Fin d) → LinearMap.range (P+t • Q) := fun i => ⟨f t i, mem i⟩
  have hg : LinearIndependent ℝ g :=
    LinearIndependent.of_comp (LinearMap.range (P+t • Q)).subtype ht
  have bad : d + 1 ≤ d := by
    simpa only [Fintype.card_option, Fintype.card_fin] using hg.fintype_card_le_finrank.trans (maximal t)
  exact Nat.not_succ_le_self _ bad

variable {B : Type} [AddCommGroup B] [Module ℝ B] [FiniteDimensional ℝ E]

def test (A : U →ₗ[ℝ] B →ₗ[ℝ] E) {t : ℕ} (T : Fin t → B) :
    U →ₗ[ℝ] Fin t → E where
  toFun u j := A u (T j)
  map_add' u v := by ext; simp
  map_smul' c u := by ext; simp

/-- All maps from the family that vanish on the t chosen vectors have
    image in a single S with t times its dimension at most dim U. -/
theorem common (A : U →ₗ[ℝ] B →ₗ[ℝ] E) (t : ℕ) :
    ∃ (T : Fin t → B) (S : Submodule ℝ E),
      t * finrank ℝ S ≤ finrank ℝ U ∧
      ∀ u, (∀ j, A u (T j) = 0) → ∀ b, A u b ∈ S := by
  classical
  let rankAt := fun T : Fin t → B => finrank ℝ (LinearMap.range (test A T))
  let R := Set.range rankAt
  have hfin : R.Finite := (Set.finite_Iic (finrank ℝ U)).subset (by
    rintro _ ⟨T,rfl⟩
    exact LinearMap.finrank_range_le (test A T))
  obtain ⟨_,⟨T,rfl⟩, hT⟩ := Set.exists_max_image R id hfin (Set.range_nonempty _)
  let P := test A T
  have dir (V : Fin t → B) (u : U) (hu : P u = 0) :
      test A V u ∈ LinearMap.range P := by
    apply tangent P (test A V) _ u hu
    intro a
    have eq : P + a • test A V = test A (T + a • V) := by
      ext v j
      simp [P, test]
    rw [eq]
    exact hT _ (Set.mem_range_self (T + a • V))
  let one := LinearMap.single ℝ (fun _ : Fin t => E)
  let S : Submodule ℝ E := ⨅ i, (LinearMap.range P).comap (one i)
  have hmem (f : Fin t → S) : (fun i => (f i).val) ∈ LinearMap.range P := by
    have hs : (fun i => (f i).val) = ∑ i, one i (f i).val := by
      funext j
      simp [one, Finset.sum_apply, Pi.single_apply]
    rw [hs]
    apply Submodule.sum_mem
    intro i _
    exact ((Submodule.mem_iInf _).mp (f i).property i)
  let inj : (Fin t → S) →ₗ[ℝ] LinearMap.range P :=
    { toFun := fun f => ⟨_,hmem f⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hinj : Function.Injective inj := by
    intro f g h
    ext i
    exact congrFun (congrArg Subtype.val h) i
  have size := (LinearMap.finrank_le_finrank_of_injective hinj).trans
    (LinearMap.finrank_range_le P)
  refine ⟨T,S,?_,?_⟩
  · simpa [Module.finrank_pi_fintype] using size
  intro u hu b
  apply (Submodule.mem_iInf _).mpr
  intro i
  have e : one i (A u b) = test A (Pi.single i b) u := by
    funext j
    by_cases h : j = i <;> simp [test, one, Pi.single_apply, h]
  change one i (A u b) ∈ LinearMap.range P
  rw [e]
  exact dir _ u (funext hu)

#print axioms Projected.tangent
#print axioms Projected.common

end
end Projected
