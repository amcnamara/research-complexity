import Mathlib.Analysis.InnerProductSpace.Projection
import Mathlib.LinearAlgebra.Trace
import Mathlib.Tactic.Linarith
open Module Finset LinearMap
open scoped RealInnerProductSpace TensorProduct

/-! Project the recovery identity on the input side. The exceptional
    moments can have arbitrary norm and can be chosen jointly with all others. -/
namespace MixedStability
variable {E I : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [Fintype I] [DecidableEq I]

theorem input_trace (w v : I → E) (H : Finset I)
    (recover : ∀ x : E, ∑ i, ⟪w i, x⟫ • v i = (1/4 : ℝ) • x) :
    ((finrank ℝ E : ℝ) - H.card) / 4 ≤
      ∑ i, if i ∈ H then 0 else ‖w i‖ * ‖v i‖ := by
  classical
  let K := Submodule.span ℝ (Set.range fun i : ↥H => w i)
  let L := Kᗮ
  have hk : finrank ℝ K ≤ H.card := by
    have h := finrank_range_le_card (R := ℝ) (fun i : ↥H => w i)
    rw [Fintype.card_coe] at h
    exact h
  have hd : finrank ℝ E ≤ finrank ℝ L + H.card := by
    have h : finrank ℝ K + finrank ℝ L = finrank ℝ E := K.finrank_add_finrank_orthogonal
    omega
  let a : I → Dual ℝ L := fun i => (innerₗ E (w i)).comp L.subtype
  let b : I → L := fun i => L.orthogonalProjection (v i)
  let A (i : I) := dualTensorHom ℝ L L (a i ⊗ₜ[ℝ] b i)
  have eq : ∑ i, A i = (1/4 : ℝ) • (LinearMap.id : L →ₗ[ℝ] L) := by
    apply LinearMap.ext
    intro x
    have h := congrArg L.orthogonalProjection (recover x)
    rw [map_sum, map_smul, Submodule.orthogonalProjection_mem_subspace_eq_self] at h
    simp only [map_smul] at h
    rw [LinearMap.sum_apply, LinearMap.smul_apply, id_apply]
    simp only [A, dualTensorHom_apply]
    exact h
  have cost (i : I) :
      trace ℝ L (A i) ≤ if i ∈ H then 0 else ‖w i‖ * ‖v i‖ := by
    unfold A
    rw [trace_eq_contract_apply, contractLeft_apply]
    change ⟪w i, (b i : E)⟫ ≤ _
    split
    · next hi =>
      have hw : w i ∈ K := Submodule.subset_span ⟨⟨i, hi⟩, rfl⟩
      exact le_of_eq ((K.mem_orthogonal _).mp (b i).property (w i) hw)
    · have hb : ‖b i‖ ≤ ‖v i‖ :=
        (L.orthogonalProjection.le_of_opNorm_le L.orthogonalProjection_norm_le (v i)).trans
          (by rw [one_mul])
      exact (real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left hb (norm_nonneg _))
  calc
    _ ≤ (1/4 : ℝ) * finrank ℝ L := by
      have h : (finrank ℝ E : ℝ) ≤ finrank ℝ L + (H.card : ℝ) := by exact_mod_cast hd
      linarith
    _ = trace ℝ L (∑ i, A i) := by rw [eq, map_smul, trace_id, smul_eq_mul]
    _ ≤ _ := by rw [map_sum]; exact sum_le_sum fun i _ => cost i

/-- At a successful label the sum of the two projection measures
    over the selected features must exceed d τ / 8. The restricted
    covariance estimate enters only through small and budget. -/
theorem support_load (w v : I → E) (t z : I → ℝ) {τ c : ℝ}
    (dim : 0 < finrank ℝ E) (pos : 0 < τ) (hc : 0 ≤ c)
    (ht : ∀ i, 0 ≤ t i) (hz : ∀ i, 0 ≤ z i)
    (recover : ∀ x : E, ∑ i, ⟪w i, x⟫ • v i = (1/4 : ℝ) • x)
    (small : ∀ i, t i ≤ τ → ‖w i‖ ≤ c * z i)
    (budget : c * (∑ i, z i * ‖v i‖) ≤ (finrank ℝ E : ℝ) / 16) :
    (finrank ℝ E : ℝ) * τ / 8 < ∑ i, t i := by
  let H := univ.filter fun i => τ < t i
  have hd : (0 : ℝ) < finrank ℝ E := by exact_mod_cast dim
  have bound : ((finrank ℝ E : ℝ) - H.card) / 4 ≤ (finrank ℝ E : ℝ) / 16 := by
    refine (input_trace w v H recover).trans (le_trans ?_ budget)
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    rw [← mul_assoc]
    split
    · exact mul_nonneg (mul_nonneg hc (hz i)) (norm_nonneg _)
    · next hi =>
      have le : t i ≤ τ := le_of_not_gt fun h => hi (mem_filter.mpr ⟨mem_univ _, h⟩)
      exact mul_le_mul_of_nonneg_right (small i le) (norm_nonneg _)
  have many : (finrank ℝ E : ℝ) / 8 < H.card := by linarith
  calc
    _ = (finrank ℝ E : ℝ) / 8 * τ := by ring
    _ < (H.card : ℝ) * τ := mul_lt_mul_of_pos_right many pos
    _ = ∑ _i ∈ H, τ := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ H, t i := sum_le_sum fun _ hi => (mem_filter.mp hi).2.le
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ H) fun i _ _ => ht i

#print axioms input_trace
#print axioms support_load
end MixedStability
