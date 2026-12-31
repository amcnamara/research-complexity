import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A relative correction can restore a prescribed finite list of moments. -/
namespace Balance

open Finset
noncomputable section

variable {I E : Type*} [Fintype I] [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Costs in an arbitrary separating direction. The leverage bound is with
respect to the reference weights μ. The retained weights z may vanish. -/
theorem cover_cost (μ z v : I → ℝ) (ε L : ℝ)
    (hz : ∀ i, 0 ≤ z i) (hu : ∀ i, z i ≤ μ i) (he : 0 ≤ ε)
    (hδ : (1 + ε) * L * (∑ i, (μ i - z i)) ≤ ε)
    (hv : ∀ i, |v i| ≤ L * ∑ j, μ j * |v j|) :
    (∑ i, (μ i - z i) * v i) ≤ ∑ i, ε * z i * |v i| := by
  let a := ∑ j, μ j * |v j|
  have ha : 0 ≤ a := sum_nonneg fun i _ =>
    mul_nonneg ((hz i).trans (hu i)) (abs_nonneg _)
  have h₁ : (∑ i, (μ i - z i) * |v i|) ≤ (∑ i, (μ i - z i)) * (L*a) := by
    rw [sum_mul]
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hv i) (sub_nonneg.mpr (hu i))
  have h₂ := mul_le_mul_of_nonneg_left h₁ (show 0 ≤ 1+ε by linarith)
  have h₃ := mul_le_mul_of_nonneg_right hδ ha
  have h₄ : (∑ i, (μ i - z i) * |v i|) = a - ∑ i, z i * |v i| := by
    simp only [a, sub_mul, sum_sub_distrib]
  refine le_trans (b := ∑ i, (μ i - z i) * |v i|) (sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (le_abs_self _) (sub_nonneg.mpr (hu i))) ?_
  simp only [mul_assoc ε, ← mul_sum]
  rw [h₄] at h₂ ⊢
  linarith only [h₂, h₃]

/-- Jointly repair every component of x without changing any weight by more
than ε times the retained weight, given the uniform leverage bound. -/
theorem repair (μ z : I → ℝ) (x : I → E) (ε L : ℝ)
    (hz : ∀ i, 0 ≤ z i) (hu : ∀ i, z i ≤ μ i) (he : 0 ≤ ε)
    (hδ : (1 + ε) * L * (∑ i, (μ i - z i)) ≤ ε)
    (hv : ∀ f : E →L[ℝ] ℝ, ∀ i, |f (x i)| ≤ L * ∑ j, μ j * |f (x j)|) :
    ∃ e : I → ℝ, (∀ i, |e i| ≤ ε * z i) ∧
      (∑ i, (z i + e i) • x i) = ∑ i, μ i • x i := by
  classical
  let M : (I → ℝ) →ₗ[ℝ] E :=
    { toFun := fun y => ∑ i, y i • x i
      map_add' := by intros; simp only [Pi.add_apply, add_smul, sum_add_distrib]
      map_smul' := by intros; simp only [Pi.smul_apply, smul_eq_mul, mul_smul,
        RingHom.id_apply, smul_sum] }
  let r : I → ℝ := fun i => ε * z i
  let Z := M '' (Set.Icc (-r) r)
  have hc : Convex ℝ Z := (convex_Icc (-r) r).linear_image M
  have hm : Continuous M := by
    exact continuous_finset_sum _ fun i _ => (continuous_apply i).smul continuous_const
  have hk : IsCompact Z := isCompact_Icc.image hm
  have ht : M (μ - z) ∈ Z := by
    by_contra h
    obtain ⟨f, u, hf, hgt⟩ := geometric_hahn_banach_closed_point hc hk.isClosed h
    let v := fun i => f (x i)
    let e := fun i => if 0 ≤ v i then r i else -r i
    have he' : e ∈ Set.Icc (-r) r := by
      have hr : ∀ i, 0 ≤ r i := fun i => mul_nonneg he (hz i)
      constructor <;> intro i <;> simp only [Pi.neg_apply, e] <;>
        split <;> linarith [hr i]
    have hlt := (hf _ ⟨e, he', rfl⟩).trans hgt
    have hsum (y : I → ℝ) : f (M y) = ∑ i, y i * v i := by
      change f (∑ i, y i • x i) = _
      simp only [map_sum, map_smul, smul_eq_mul, v]
    have hmul (i : I) : e i * v i = ε * z i * |v i| := by
      dsimp only [e, r]
      split
      next h => rw [abs_of_nonneg h]
      next h => rw [abs_of_neg (lt_of_not_ge h)]; ring
    rw [hsum, hsum] at hlt
    simp only [Pi.sub_apply, hmul] at hlt
    exact (not_lt_of_ge (cover_cost μ z v ε L hz hu he hδ (hv f))) hlt
  obtain ⟨e, he', hM⟩ := ht
  refine ⟨e, fun i => abs_le.mpr ⟨he'.1 i, he'.2 i⟩, ?_⟩
  change M (z + e) = M μ
  rw [map_add, hM, map_sub]
  abel

end

#print axioms cover_cost
#print axioms repair
end Balance
