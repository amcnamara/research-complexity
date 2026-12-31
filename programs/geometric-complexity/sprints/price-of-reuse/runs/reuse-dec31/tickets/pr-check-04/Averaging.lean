import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
open scoped RealInnerProductSpace

/-! An independent Euclidean averaging argument for the load on saturated
recipients. No optimization over projections or assumptions on conditioning. -/
namespace LengthCheck

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (S : Finset ι) (v : ι → E)

/-- With positive total length, some rescaled summand controls the next
squared error. The strict inequality argument discards zero vectors. -/
theorem one_step (h : 0 < ∑ i ∈ S, ‖v i‖) (e : E) :
    ∃ i ∈ S, ∃ c : ℝ,
      ‖e + (∑ j ∈ S, v j) - c • v i‖^2 ≤ ‖e‖^2 + (∑ j ∈ S, ‖v j‖)^2 := by
  let z := ∑ i ∈ S, v i
  let M := ∑ i ∈ S, ‖v i‖
  let u := e + z
  have good : ∃ i ∈ S, 0 < ‖v i‖ ∧
      ‖v i‖ * ⟪u, z⟫ ≤ M * ⟪u, v i⟫ := by
    by_contra! bad
    have small (i) (hi : i ∈ S) : 0 ≤ ‖v i‖ * ⟪u, z⟫ - M * ⟪u, v i⟫ := by
      rcases (norm_nonneg (v i)).eq_or_lt with hz | hp
      · simp [norm_eq_zero.mp hz.symm]
      · exact sub_nonneg.mpr (bad i hi hp).le
    obtain ⟨i, hi, hne⟩ := exists_ne_zero_of_sum_ne_zero h.ne'
    have contradiction := sum_pos' small
      ⟨i, hi, sub_pos.mpr (bad i hi (lt_of_le_of_ne (norm_nonneg _) (Ne.symm hne)))⟩
    rw [sum_sub_distrib, ← sum_mul, ← mul_sum, ← inner_sum] at contradiction
    simp [M, z] at contradiction
  obtain ⟨i, hi, hv, hu⟩ := good
  let c := M / ‖v i‖
  have hc : 0 ≤ c := div_nonneg h.le hv.le
  have hn : ‖c • v i‖ = M := by
    rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hc]
    exact div_mul_cancel₀ _ hv.ne'
  have cmp : ⟪u, z⟫ ≤ ⟪u, c • v i⟫ := by
    rw [real_inner_smul_right]
    unfold c
    rw [div_mul_eq_mul_div, le_div_iff₀ hv, mul_comm]
    exact hu
  refine ⟨i, hi, c, ?_⟩
  change ‖u - c • v i‖^2 ≤ ‖e‖^2 + M^2
  have eq := norm_sub_sq_real u z
  rw [show u - z = e from add_sub_cancel_right _ _] at eq
  rw [norm_sub_sq_real, hn]
  linarith [sq_nonneg ‖z‖]

/-- A sum of r samples with repetitions lies in the span of at most r
original vectors. Dividing by r later costs no further directions. -/
theorem repeated (h : 0 < ∑ i ∈ S, ‖v i‖) (r : ℕ) :
    ∃ T ⊆ S, T.card ≤ r ∧ ∃ y ∈ Submodule.span ℝ (v '' (T : Set ι)),
      ‖(r : ℝ) • (∑ i ∈ S, v i) - y‖^2 ≤ (r : ℝ) * (∑ i ∈ S, ‖v i‖)^2 := by
  classical
  induction r with
  | zero => exact ⟨∅, empty_subset _, by simp, 0, Submodule.zero_mem _, by simp⟩
  | succ r ih =>
    obtain ⟨T, hT, ht, y, hy, he⟩ := ih
    let z := ∑ i ∈ S, v i
    obtain ⟨i, hi, c, hc⟩ := one_step S v h ((r : ℝ) • z - y)
    refine ⟨insert i T, insert_subset hi hT, (card_insert_le _ _).trans (Nat.succ_le_succ ht),
      y + c • v i, ?_, ?_⟩
    · apply Submodule.add_mem
      · refine Submodule.span_mono ?_ hy
        exact Set.image_mono (show (T : Set ι) ⊆ ↑(insert i T) from fun a ha =>
          mem_insert_of_mem ha)
      · apply Submodule.smul_mem
        exact Submodule.subset_span ⟨i, mem_insert_self _ _, rfl⟩
    · rw [Nat.cast_succ, add_smul, one_smul, add_mul, one_mul]
      have re : (r : ℝ) • z + z - (y + c • v i) = (r : ℝ) • z - y + z - c • v i := by
        abel
      change ‖(r : ℝ) • z + z - (y + c • v i)‖^2 ≤ _
      rw [re]
      exact hc.trans (add_le_add_right he _)

/-- If no sparse span gets within the given squared distance, the sum of
the Euclidean lengths must grow with the square root of the quota. -/
theorem length_bound {L : ℕ} (hl : 0 < L) (gap : ℝ)
    (far : ∀ T ⊆ S, T.card ≤ L → ∀ y ∈ Submodule.span ℝ (v '' (T : Set ι)),
      gap ≤ ‖(∑ i ∈ S, v i) - y‖^2) :
    (L : ℝ) * gap ≤ (∑ i ∈ S, ‖v i‖)^2 := by
  have hL : 0 < (L : ℝ) := by exact_mod_cast hl
  rcases (sum_nonneg (s := S) (fun i _ => norm_nonneg (v i))).eq_or_lt with hz | hp
  · have h := far ∅ (empty_subset _) (by simp) 0 (Submodule.zero_mem _)
    have z : ∑ i ∈ S, v i = 0 := norm_eq_zero.mp
      (le_antisymm ((norm_sum_le _ _).trans hz.ge) (norm_nonneg _))
    simp only [z, sub_zero, norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
      zero_pow] at h
    exact (mul_nonpos_of_nonneg_of_nonpos hL.le h).trans (sq_nonneg _)
  obtain ⟨T, hT, ht, y, hy, he⟩ := repeated S v hp L
  have bound := far T hT ht ((L : ℝ)⁻¹ • y) (Submodule.smul_mem _ _ hy)
  apply le_of_mul_le_mul_left _ hL
  calc
    _ ≤ (L : ℝ) * ((L : ℝ) * ‖(∑ i ∈ S, v i) - (L : ℝ)⁻¹ • y‖^2) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left bound hL.le) hL.le
    _ = ‖(L : ℝ) • ((∑ i ∈ S, v i) - (L : ℝ)⁻¹ • y)‖^2 := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos hL]
      ring
    _ ≤ _ := by rw [smul_sub, smul_inv_smul₀ hL.ne']; exact he

#print axioms one_step
#print axioms repeated
#print axioms length_bound
end LengthCheck
