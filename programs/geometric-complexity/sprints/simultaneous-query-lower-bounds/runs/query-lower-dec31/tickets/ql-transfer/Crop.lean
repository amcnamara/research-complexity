import Mathlib.Analysis.Normed.Module.FiniteDimension

/-! A fixed projection that preserves one peak evaluation rank separates all
data in the pencil. Compare the perturbation in BitSelection.tangent at
bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699 in programs/geometric-complexity/
sprints/simultaneous-linear-queries/runs/queries-dec31/reports/AffineSelection.lean. -/

open Filter Topology Module
namespace QueryCrop
variable {U V Z Y : Type*} [AddCommGroup U] [Module ℝ U]
  [AddCommGroup Z] [Module ℝ Z] [AddCommGroup V] [Module ℝ V]
  [FiniteDimensional ℝ V] [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  {r : ℕ}

theorem fixed (A : U →ₗ[ℝ] V) (P : V →ₗ[ℝ] Y) (v : Fin r → U)
    (pivot : LinearIndependent ℝ (fun i => P (A (v i))))
    (cap : finrank ℝ (LinearMap.range A) ≤ r)
    (x y : U) (eq : P (A x) = P (A y)) : A x = A y := by
  let D := P.domRestrict (LinearMap.range A)
  let w (i : Fin r) : LinearMap.range D :=
    ⟨P (A (v i)), ⟨⟨A (v i), v i, rfl⟩, rfl⟩⟩
  have hw : LinearIndependent ℝ w := LinearIndependent.of_comp (LinearMap.range D).subtype pivot
  have hr := hw.fintype_card_le_finrank
  rw [Fintype.card_fin] at hr
  have hzero : finrank ℝ (LinearMap.ker D) = 0 := by
    have := D.finrank_range_add_finrank_ker
    omega
  have hinj := LinearMap.ker_eq_bot.mp (Submodule.finrank_eq_zero.mp hzero)
  have same : (⟨A x, x, rfl⟩ : LinearMap.range A) = ⟨A y, y, rfl⟩ := hinj eq
  exact congrArg Subtype.val same

theorem crop (T : Z →ₗ[ℝ] (U →ₗ[ℝ] V)) (P : V →ₗ[ℝ] Y)
    (z : Z) (v : Fin r → U)
    (pivot : LinearIndependent ℝ (fun i => P (T z (v i))))
    (cap : ∀ t, finrank ℝ (LinearMap.range (T t)) ≤ r)
    (separate : Function.Injective (fun x t => T t x)) :
    Function.Injective (fun x t => P (T t x)) := by
  intro x y eq
  have first := fixed (T z) P v pivot (cap z) x y (congrFun eq z)
  apply separate
  funext w
  let f (a : ℝ) (i : Fin r) := P (T z (v i)) + a • P (T w (v i))
  have hc : ContinuousAt f 0 := by
    apply continuousAt_pi.mpr
    intro i
    exact continuousAt_const.add (continuousAt_id.smul continuousAt_const)
  have h0 : LinearIndependent ℝ (f 0) := by simpa [f] using pivot
  have ev : ∀ᶠ a in 𝓝[≠] (0 : ℝ), LinearIndependent ℝ (f a) :=
    (hc.tendsto.eventually h0.eventually).filter_mono nhdsWithin_le_nhds
  have nz : ∀ᶠ a in 𝓝[≠] (0 : ℝ), a ≠ 0 := self_mem_nhdsWithin
  obtain ⟨a, ha, hi⟩ := (nz.and ev).exists
  have pt : LinearIndependent ℝ (fun i => P (T (z + a • w) (v i))) := by
    simpa [f] using hi
  have aux := fixed _ P v pt (cap _) x y (congrFun eq _)
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, first,
    add_right_inj] at aux
  simpa [smul_smul, ha] using congrArg (fun v : V => a⁻¹ • v) aux

#print axioms fixed
#print axioms crop
end QueryCrop
