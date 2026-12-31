import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Analysis.NormedSpace.RCLike
import Mathlib.Analysis.Normed.Module.FiniteDimension

/-!
A uniform perturbation for all short combinations. Apply to the open cone
of matrices of rank at least r. The construction of a basis in that cone
and the choice of its dimension are separate hand arguments.
-/

open Filter Topology
noncomputable section
namespace SimultaneousQueries

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {s : ℕ}

def mask (N : Fin s → V) (x : ℝ) : V :=
  ∑ j : Fin s, x ^ (j : ℕ) • N j

theorem unperturbed (N : Fin s → V) (G : Set V)
    (h : ∀ w : Fin s → ℝ, w ≠ 0 → (∑ j, w j • N j) ∈ G)
    (x : Fin s → ℝ) (hx : Function.Injective x)
    (c : Fin s → ℝ) (hc : c ≠ 0) :
    (∑ i, c i • mask N (x i)) ∈ G := by
  simp only [mask, Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_smul]
  apply h
  intro heq
  exact hc (Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hx (congrFun heq))

theorem allShortCombinations {ι : Type*} [Finite ι] (N : Fin s → V)
    (G : Set V) (ho : IsOpen G)
    (cone : ∀ (a : ℝ) (v : V), a ≠ 0 → a • v ∈ G → v ∈ G)
    (h : ∀ w : Fin s → ℝ, w ≠ 0 → (∑ j, w j • N j) ∈ G)
    (x : ι → ℝ) (hx : Function.Injective x) (D : ι → V) :
    ∀ᶠ e : ℝ in 𝓝 0, ∀ f : Fin s ↪ ι, ∀ c : Fin s → ℝ, c ≠ 0 →
      (∑ i, c i • (mask N (x (f i)) + e • D (f i))) ∈ G := by
  classical
  apply eventually_all.mpr
  intro f
  let F (e : ℝ) (c : Fin s → ℝ) := ∑ i, c i • (mask N (x (f i)) + e • D (f i))
  have hcont : Continuous (fun z : ℝ × (Fin s → ℝ) => F z.1 z.2) := by
    unfold F
    fun_prop
  have hev : ∀ᶠ e : ℝ in 𝓝 0, ∀ c ∈ Metric.sphere (0 : Fin s → ℝ) 1, F e c ∈ G := by
    apply (isCompact_sphere _ _).eventually_forall_of_forall_eventually
    intro c hc
    have hn : c ≠ 0 := by
      intro hz
      simp [hz] at hc
    have h0 : F 0 c ∈ G := by
      simpa [F] using unperturbed N G h (x ∘ f) (hx.comp f.injective) c hn
    exact hcont.continuousAt (ho.mem_nhds h0)
  filter_upwards [hev] with e he
  intro c hc
  apply cone ‖c‖⁻¹ _ (inv_ne_zero (norm_ne_zero_iff.mpr hc))
  have hs : ‖c‖⁻¹ • c ∈ Metric.sphere (0 : Fin s → ℝ) 1 := by
    simpa [Metric.mem_sphere] using norm_smul_inv_norm (𝕜 := ℝ) hc
  simpa only [F, Pi.smul_apply, smul_eq_mul, Finset.smul_sum, smul_smul] using he _ hs


abbrev Operators (n : ℕ) := (Fin n → ℝ) →L[ℝ] (Fin n → ℝ)

def high (n r : ℕ) : Set (Operators n) :=
  {v | ↑r ≤ v.toLinearMap.rank}

theorem highRank {ι : Type*} [Finite ι] {n r : ℕ} (N : Fin s → Operators n)
    (h : ∀ w : Fin s → ℝ, w ≠ 0 → (∑ j, w j • N j) ∈ high n r)
    (x : ι → ℝ) (hx : Function.Injective x) (D : ι → Operators n) :
    ∀ᶠ e : ℝ in 𝓝 0, ∀ f : Fin s ↪ ι, ∀ c : Fin s → ℝ, c ≠ 0 →
      (∑ i, c i • (mask N (x (f i)) + e • D (f i))) ∈ high n r := by
  refine allShortCombinations N _ (isOpen_setOf_nat_le_rank r) ?_ h x hx D
  intro a v _ ha
  simp only [Set.mem_setOf_eq, LinearMap.rank] at ha ⊢
  apply le_trans ha
  apply Submodule.rank_mono
  rintro y ⟨z, rfl⟩
  exact Submodule.smul_mem _ a (LinearMap.mem_range_self v.toLinearMap z)

/-- The same auxiliary indices suffice to recover any old reading. -/
theorem recover (N : Fin s → V) (y : Fin s → ℝ) (hy : Function.Injective y)
    (x e : ℝ) (he : e ≠ 0) (D : V) :
    ∃ c : Fin s → ℝ, e⁻¹ •
      ((mask N x + e • D) - ∑ i, c i • mask N (y i)) = D := by
  have hu : IsUnit (Matrix.vandermonde y) :=
    (Matrix.isUnit_iff_isUnit_det _).mpr
      (isUnit_iff_ne_zero.mpr (Matrix.det_vandermonde_ne_zero_iff.mpr hy))
  obtain ⟨c, hc⟩ := Matrix.vecMul_surjective_iff_isUnit.mpr hu
    (fun j : Fin s => x ^ (j : ℕ))
  have hm : (∑ i, c i • mask N (y i)) = mask N x := by
    simp only [mask, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_smul]
    exact Finset.sum_congr rfl (fun j _ => congrArg (fun a : ℝ => a • N j) (congrFun hc j))
  refine ⟨c, ?_⟩
  rw [hm, add_sub_cancel_left, inv_smul_smul₀ he]

#print axioms highRank
#print axioms recover
end SimultaneousQueries
