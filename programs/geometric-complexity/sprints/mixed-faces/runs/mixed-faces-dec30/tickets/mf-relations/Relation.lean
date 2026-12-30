import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace MixedRelation
open Finset Module Real

variable {E F G : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F] [AddCommGroup G] [Module ℝ G]

/-- Columns of coefficients are elements of E. Equal measured combinations
have equal readings, so evaluation on the range is unambiguous. -/
theorem common_decoder (Z : E →ₗ[ℝ] F) (A : E →ₗ[ℝ] G) :
    LinearMap.ker Z ≤ LinearMap.ker A ↔
      ∃ V : F →ₗ[ℝ] G, A = V.comp Z := by
  constructor
  · intro h
    obtain ⟨W, hw⟩ := Z.rangeRestrict.exists_rightInverse_of_surjective Z.range_rangeRestrict
    let U := A.comp W
    obtain ⟨V, hV⟩ := U.exists_extend
    refine ⟨V, ?_⟩
    ext x
    change A x = V (Z.rangeRestrict x : F)
    rw [show V (Z.rangeRestrict x : F) = U (Z.rangeRestrict x) from LinearMap.congr_fun hV (Z.rangeRestrict x)]
    have e : x - W (Z.rangeRestrict x) ∈ LinearMap.ker Z := by
      rw [LinearMap.mem_ker, map_sub, sub_eq_zero]
      exact (congrArg (fun t : LinearMap.range Z => (t : F))
        (LinearMap.congr_fun hw (Z.rangeRestrict x))).symm
    have := LinearMap.mem_ker.mp (h e)
    rwa [map_sub, sub_eq_zero] at this
  · rintro ⟨V, rfl⟩ x hx
    rw [LinearMap.mem_ker] at hx ⊢
    rw [LinearMap.comp_apply, hx, map_zero]

/-- Linear contrasts can cancel fewer available extra rows than free bits. -/
theorem cancel [FiniteDimensional ℝ E] [FiniteDimensional ℝ F] (B : E →ₗ[ℝ] F)
    (h : finrank ℝ F < finrank ℝ E) : ∃ u : E, u ≠ 0 ∧ B u = 0 := by
  by_contra! hn
  have ker : LinearMap.ker B = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    rw [Submodule.mem_bot]
    by_contra hne
    exact hn x hne (LinearMap.mem_ker.mp hx)
  exact (not_le.mpr h) (LinearMap.finrank_le_finrank_of_injective
    (LinearMap.ker_eq_bot.mp ker))

/-- Restriction of the common map to the mask intersection determines
a bit of the address. The target of a row may be vector-valued. -/
theorem read_bit {X : Type*} (t : X → E) (q : X) (a : X → ℝ)
    (M U V : E →ₗ[ℝ] F) (S : Submodule ℝ E)
    (h : ∀ x, V (t x) = M (t x) - a q • U (t x))
    (kill : ∀ v ∈ S, V v = 0) (local_mem : t q ∈ S)
    (payload : U (t q) ≠ 0) :
    (∀ v ∈ Submodule.span ℝ (Set.range t) ⊓ S, M v = 0) ↔ a q = 0 := by
  constructor
  · intro H
    have mh := H (t q) ⟨Submodule.subset_span (Set.mem_range_self q), local_mem⟩
    have hq := h q
    rw [kill _ local_mem, mh, zero_sub, eq_comm, neg_eq_zero] at hq
    exact (smul_eq_zero.mp hq).resolve_right payload
  · intro ha v hv
    have heq : V v = M v := by
      have hv1 := hv.1
      clear hv
      induction hv1 using Submodule.span_induction with
      | mem u hu =>
        obtain ⟨x, rfl⟩ := hu
        rw [h, ha, zero_smul, sub_zero]
      | zero => simp
      | add x y _ _ hx hy => rw [map_add, map_add, hx, hy]
      | smul r x _ hx => rw [map_smul, map_smul, hx]
    exact heq.symm.trans (kill _ hv.2)

/-- Adaptive erasures may lower the detected rank by at most the budget. -/
theorem erase [FiniteDimensional ℝ E] (H B D : Submodule ℝ E)
    (k : ℕ) (hD : finrank ℝ D ≤ k) :
    finrank ℝ ↥(H ⊔ B) - finrank ℝ H ≤
      (finrank ℝ ↥((H ⊔ D) ⊔ B) - finrank ℝ ↥(H ⊔ D)) + k := by
  have e := H.finrank_sup_add_finrank_inf_eq D
  have mo := Submodule.finrank_mono
    (show H ⊔ B ≤ (H ⊔ D) ⊔ B from sup_le_sup_right le_sup_left _)
  omega

/-- Scalar estimate for nonuniform sampling with a separate rank budget. -/
theorem price (c v t : ℝ) (hc : 0 < c) (hv : 0 < v) (ht : 0 < t) :
    v * exp (-(t * √(v/c))) ≤ 2*c/t^2 := by
  let u := t * √(v/c)
  have pos : 0 < u := mul_pos ht (sqrt_pos.mpr (div_pos hv hc))
  have est : u^2/2 ≤ exp u := by linarith [quadratic_le_exp_of_nonneg pos.le]
  rw [exp_neg, ← div_eq_mul_inv]
  apply (div_le_div_iff₀ (exp_pos _) (sq_pos_of_pos ht)).mpr
  calc
    _ = 2*c*(u^2/2) := by
      dsimp [u]
      rw [mul_pow, sq_sqrt (div_pos hv hc).le]
      field_simp
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left est (by positivity)

#print axioms MixedRelation.common_decoder
#print axioms MixedRelation.cancel
#print axioms MixedRelation.read_bit
#print axioms MixedRelation.erase
#print axioms MixedRelation.price
end MixedRelation
