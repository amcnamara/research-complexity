import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

namespace SurvivingInteractions
open Module

/-- Restricting to a few coordinates distinguishes any subspace of that dimension. -/
theorem readCoordinates {P : Type} [Fintype P] (n : ℕ)
    (K : Submodule ℝ (P → ℝ)) (size : finrank ℝ K ≤ n) :
    ∃ B : Finset P, B.card ≤ n ∧
      ∀ x ∈ K, (∀ i ∈ B, x i = 0) → x = 0 := by
  classical
  induction n generalizing K with
  | zero =>
    refine ⟨∅, by simp, ?_⟩
    have eq := Submodule.finrank_eq_zero.mp (Nat.eq_zero_of_le_zero size)
    simp [eq]
  | succ n ih =>
    by_cases trivialK : K = ⊥
    · exact ⟨∅, by simp, by simp [trivialK]⟩
    obtain ⟨x,hx,nz⟩ := (Submodule.ne_bot_iff K).mp trivialK
    obtain ⟨i,ne⟩ : ∃ i, x i ≠ 0 := by
      by_contra! h
      exact nz (funext h)
    let p : (P → ℝ) →ₗ[ℝ] ℝ := LinearMap.proj i
    have lt : K ⊓ LinearMap.ker p < K := by
      refine lt_of_le_of_ne inf_le_left ?_
      intro h
      have m : x ∈ K ⊓ LinearMap.ker p := by rwa [h]
      exact ne (LinearMap.mem_ker.mp m.2)
    have dec := Submodule.finrank_lt_finrank_of_lt lt
    obtain ⟨B,card,ok⟩ := ih _ (by omega : finrank ℝ ↥(K ⊓ LinearMap.ker p) ≤ n)
    refine ⟨insert i B, (Finset.card_insert_le _ _).trans (by omega), ?_⟩
    intro y hy h
    exact ok y ⟨hy, LinearMap.mem_ker.mpr (h i (Finset.mem_insert_self _ _))⟩
      fun j hj => h j (Finset.mem_insert_of_mem hj)

/-- Recovery at a midpoint. When the original pivot equations were injective,
erasing an arbitrary subset requires at most one additional bit of the
pivot vector per erased equation. The coordinates can be fixed in advance
for this retained system. -/
theorem splitRecovery {P E W : Type} [Fintype P] [Fintype E]
    [AddCommGroup W] [Module ℝ W]
    (keep : (P → ℝ) →ₗ[ℝ] W) (lost : (P → ℝ) →ₗ[ℝ] (E → ℝ))
    (both : ∀ x, keep x = 0 → lost x = 0 → x = 0) :
    ∃ B : Finset P, B.card ≤ Fintype.card E ∧
      ∀ x y : P → ℝ, keep x = keep y → (∀ i ∈ B, x i = y i) → x = y := by
  let f := lost.domRestrict (LinearMap.ker keep)
  have inj : Function.Injective f := by
    intro x y h
    apply Subtype.ext
    apply sub_eq_zero.mp
    exact both _ (by rw [map_sub, LinearMap.mem_ker.mp x.property,
      LinearMap.mem_ker.mp y.property, sub_zero]) (by rw [map_sub]; exact sub_eq_zero.mpr h)
  have le := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi] at le
  obtain ⟨B,card,ok⟩ := readCoordinates _ _ le
  refine ⟨B,card,?_⟩
  intro x y eq h
  apply sub_eq_zero.mp
  exact ok _ (LinearMap.mem_ker.mpr (by rw [map_sub,eq,sub_self])) fun i hi =>
    sub_eq_zero.mpr (h i hi)

#print axioms readCoordinates
#print axioms splitRecovery
end SurvivingInteractions
