import Mathlib.Analysis.Normed.Module.FiniteDimension

/- The maximum-rank step for affine sections on the raw bit cube.
   All rows can use the same pivot columns modulo one fixed image. -/
open Filter Topology Module
noncomputable section
namespace BitSelection

variable {U V : Type*} [AddCommGroup U] [Module ℝ U]
    [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    {r : ℕ}

/-- For a pencil never exceeding r, the second map carries the kernel
of a rank r member into its image. The witness v can be any pivot tuple. -/
theorem tangent (A B : U →ₗ[ℝ] V) (v : Fin r → U)
    (hv : LinearIndependent ℝ (fun i => A (v i)))
    (bound : ∀ t : ℝ, finrank ℝ (LinearMap.range (A + t • B)) ≤ r)
    {x : U} (hx : A x = 0) : B x ∈ LinearMap.range A := by
  by_contra outside
  have miss : B x ∉ Submodule.span ℝ (Set.range fun i => A (v i)) := by
    have le : Submodule.span ℝ (Set.range fun i => A (v i)) ≤ LinearMap.range A := by
      apply Submodule.span_le.mpr
      rintro _ ⟨i, rfl⟩
      exact ⟨v i, rfl⟩
    exact fun h => outside (le h)
  let w : ℝ → Fin (r+1) → V :=
    fun t => Fin.cons (B x) (fun i => A (v i) + t • B (v i))
  have lin : LinearIndependent ℝ (w 0) := by
    simpa [w] using (linearIndependent_fin_cons.mpr ⟨hv, miss⟩)
  have hc : ContinuousAt w 0 := by
    apply continuousAt_pi.mpr
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa [w] using (continuousAt_const (x := (0:ℝ)) (y := B x))
    · simp only [w, Fin.cons_succ]
      exact continuousAt_const.add (continuousAt_id.smul continuousAt_const)
  have ev : ∀ᶠ t in 𝓝[≠] (0:ℝ), LinearIndependent ℝ (w t) :=
    (hc.tendsto.eventually lin.eventually).filter_mono nhdsWithin_le_nhds
  have nz : ∀ᶠ t in 𝓝[≠] (0:ℝ), t ≠ 0 := self_mem_nhdsWithin
  obtain ⟨t, ht, hw⟩ := (nz.and ev).exists
  let P := LinearMap.range (A + t • B)
  have inside (i : Fin (r+1)) : w t i ∈ P := by
    refine Fin.cases ?_ (fun j => ?_) i
    · refine ⟨t⁻¹ • x, ?_⟩
      simp [w, hx, smul_smul, ht]
    · refine ⟨v j, ?_⟩
      simp [w]
  have li : LinearIndependent ℝ (fun i => (⟨w t i, inside i⟩ : P)) :=
    LinearIndependent.of_comp P.subtype hw
  have too := le_trans li.fintype_card_le_finrank (bound t)
  simp at too

/-- A fixed representation of an A-column works for B modulo the image
of A. In particular, this holds for every member of the linear family. -/
theorem pivot (A B : U →ₗ[ℝ] V) (v : Fin r → U)
    (hv : LinearIndependent ℝ (fun i => A (v i)))
    (bound : ∀ t : ℝ, finrank ℝ (LinearMap.range (A + t • B)) ≤ r)
    (x y : U) (same : A x = A y) : B x - B y ∈ LinearMap.range A := by
  rw [← map_sub]
  apply tangent A B v hv bound
  rw [map_sub, same, sub_self]

#print axioms tangent
#print axioms pivot
end BitSelection
