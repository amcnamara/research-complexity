import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/- Two-sided perturbations in (36). The left and right maps can change
   together even when their separate first variations vanish on a matrix. -/
open Filter Topology Module
namespace TwoSided
noncomputable section

variable {U E : Type} [AddCommGroup U] [Module ℝ U] [FiniteDimensional ℝ U]
    [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem leading (P : ℝ → U →ₗ[ℝ] E)
    (cont : ∀ u, Continuous (fun t => P t u))
    (maximal : ∀ t, finrank ℝ (LinearMap.range (P t)) ≤ finrank ℝ (LinearMap.range (P 0)))
    (a : E) (ha : ∀ t, t ≠ 0 → a ∈ LinearMap.range (P t)) :
    a ∈ LinearMap.range (P 0) := by
  classical
  by_contra out
  let d := finrank ℝ (LinearMap.range (P 0))
  let b := Module.finBasis ℝ (LinearMap.range (P 0))
  choose v hv using fun i : Fin d => LinearMap.mem_range.mp (b i).property
  let f : ℝ → Option (Fin d) → E := fun t i => match i with
    | none => a
    | some j => P t (v j)
  have eb : f 0 ∘ some = (LinearMap.range (P 0)).subtype ∘ b := by
    ext i
    simp [f, hv]
  have ind : LinearIndependent ℝ (f 0) := by
    rw [linearIndependent_option, eb]
    refine ⟨b.linearIndependent.map' _ (Submodule.ker_subtype _), fun h => out ?_⟩
    exact (Submodule.span_le.mpr (show
      Set.range ((LinearMap.range (P 0)).subtype ∘ b) ⊆ LinearMap.range (P 0) from by
        rintro _ ⟨i,rfl⟩
        exact (b i).property)) h
  have cf : Continuous f := by
    apply continuous_pi
    rintro (_ | i)
    · exact continuous_const
    · exact cont (v i)
  have ev : ∀ᶠ t in 𝓝[≠] (0:ℝ), LinearIndependent ℝ (f t) :=
    (cf.continuousAt.eventually ind.eventually).filter_mono nhdsWithin_le_nhds
  obtain ⟨t, ht, hne⟩ := (ev.and eventually_mem_nhdsWithin).exists
  have mem (i) : f t i ∈ LinearMap.range (P t) := by
    cases i with
    | some j => exact LinearMap.mem_range.mpr ⟨v j,rfl⟩
    | none => exact ha t hne
  let g : Option (Fin d) → LinearMap.range (P t) := fun i => ⟨f t i, mem i⟩
  have hg : LinearIndependent ℝ g :=
    LinearIndependent.of_comp (LinearMap.range (P t)).subtype ht
  have bad : d + 1 ≤ d := by
    simpa only [Fintype.card_option, Fintype.card_fin] using
      hg.fintype_card_le_finrank.trans (maximal t)
  exact Nat.not_succ_le_self _ bad

variable {B A : Type} [AddCommGroup B] [Module ℝ B] [AddCommGroup A] [Module ℝ A]
variable {m : ℕ}
abbrev Vec (k : ℕ) := Fin k → ℝ

def probe (Z : U →ₗ[ℝ] B →ₗ[ℝ] A) (L : A →ₗ[ℝ] Vec m) (T : Fin m → B) :
    U →ₗ[ℝ] Fin m → Vec m where
  toFun u j := L (Z u (T j))
  map_add' u v := by ext; simp
  map_smul' c u := by ext; simp

/-- If the output space is not filled at a maximal pair, every column
    of a hidden matrix killed by L belongs to the span of the tested columns. -/
theorem intersection (Z : U →ₗ[ℝ] B →ₗ[ℝ] A) (L : A →ₗ[ℝ] Vec m) (T : Fin m → B)
    (maximal : ∀ (G : A →ₗ[ℝ] Vec m) (S : Fin m → B),
      finrank ℝ (LinearMap.range (probe Z G S)) ≤ finrank ℝ (LinearMap.range (probe Z L T)))
    (proper : LinearMap.range (probe Z L T) ≠ ⊤)
    (u : U) (hu : probe Z L T u = 0) (v : B) (hv : L (Z u v) = 0) :
    Z u v ∈ Submodule.span ℝ (Set.range (fun j => Z u (T j))) := by
  classical
  by_contra out
  obtain ⟨φ,hφ,hmap⟩ := Submodule.exists_dual_map_eq_bot_of_nmem out inferInstance
  have kill (j : Fin m) : φ (Z u (T j)) = 0 := by
    apply (Submodule.mem_bot ℝ).mp
    rw [← hmap]
    exact ⟨_, Submodule.subset_span (Set.mem_range_self j), rfl⟩
  have base (j : Fin m) : L (Z u (T j)) = 0 := congrFun hu j
  have one (j : Fin m) (a : Vec m) :
      Pi.single j a ∈ LinearMap.range (probe Z L T) := by
    let F : A →ₗ[ℝ] Vec m := φ.smulRight a
    let V : Fin m → B := Pi.single j v
    let P (t : ℝ) := probe Z (L+t • F) (T+t • V)
    have hc (w : U) : Continuous (fun t => P t w) := by
      apply continuous_pi
      intro k
      change Continuous (fun t : ℝ => (L+t • F) (Z w (T k + t • V k)))
      simp only [LinearMap.add_apply, LinearMap.smul_apply, map_add, map_smul]
      fun_prop
    have hP : P 0 = probe Z L T := by simp [P]
    have hm (t) : finrank ℝ (LinearMap.range (P t)) ≤ finrank ℝ (LinearMap.range (P 0)) := by
      rw [hP]
      exact maximal _ _
    rw [← hP]
    apply leading P hc hm
    intro t ht
    have key : P t u = (t * (t * φ (Z u v))) • (Pi.single j a : Fin m → Vec m) := by
      funext k
      by_cases h : k = j
      · subst k
        simp [P, probe, V, F, base, kill, hv, smul_smul]
      · simp [P, probe, V, F, base, kill, Pi.single_apply, h]
    refine LinearMap.mem_range.mpr ⟨(t * (t * φ (Z u v)))⁻¹ • u, ?_⟩
    rw [map_smul, key, inv_smul_smul₀ (mul_ne_zero ht (mul_ne_zero ht hφ))]
  apply proper
  apply top_unique
  intro f _
  have hf : f = ∑ j, (Pi.single j (f j) : Fin m → Vec m) := by
    funext k
    simp [Finset.sum_apply, Pi.single_apply]
  rw [hf]
  exact Submodule.sum_mem _ (fun i _ => one i (f i))

#print axioms TwoSided.leading
#print axioms TwoSided.intersection

end
end TwoSided
