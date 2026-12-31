import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Projection
import Mathlib.Data.Real.Basic
open Submodule LinearMap Module

/- A stack C sends simultaneous output tests to label coefficients.
   B sends the same tests to their required measurement vectors. -/
namespace CommonCode
noncomputable section

variable {P E V : Type} [AddCommGroup P] [AddCommGroup E] [AddCommGroup V]
  [Module ℝ P] [Module ℝ E] [Module ℝ V]

theorem restrictedRank [FiniteDimensional ℝ P] (C : P →ₗ[ℝ] E) (A : Submodule ℝ P) :
    finrank ℝ (A.map C) + finrank ℝ (A ⊓ ker C : Submodule ℝ P) = finrank ℝ A := by
  have h := (C.domRestrict A).finrank_range_add_finrank_ker
  rw [range_domRestrict, ker_domRestrict, ← finrank_map_subtype_eq, map_comap_subtype] at h
  exact h

theorem defects [FiniteDimensional ℝ P] (C : P →ₗ[ℝ] E) (B : P →ₗ[ℝ] V) :
    finrank ℝ ((ker B).map C) + finrank ℝ (range B) =
    finrank ℝ ((ker C).map B) + finrank ℝ (range C) := by
  have h := restrictedRank C (ker B)
  rw [inf_comm] at h
  have g := restrictedRank B (ker C)
  have hb := B.finrank_range_add_finrank_ker
  have hc := C.finrank_range_add_finrank_ker
  omega

theorem exactStack (C : P →ₗ[ℝ] E) (B : P →ₗ[ℝ] V) :
    (∃ D : E →ₗ[ℝ] V, D.comp C = B) ↔ (ker C).map B = ⊥ := by
  constructor
  · rintro ⟨D,rfl⟩
    apply eq_bot_iff.mpr
    rintro _ ⟨x,hx,rfl⟩
    rw [mem_bot, comp_apply, (mem_ker.mp hx), map_zero]
  · intro h
    have sur : range C.rangeRestrict = ⊤ := by
      apply eq_top_iff.mpr
      rintro ⟨y,x,rfl⟩ _
      exact ⟨x,rfl⟩
    obtain ⟨G,hG⟩ := exists_rightInverse_of_surjective C.rangeRestrict sur
    obtain ⟨D,hD⟩ := (B.comp G).exists_extend
    refine ⟨D,?_⟩
    ext x
    have vanish : G (C.rangeRestrict x) - x ∈ ker C := by
      rw [mem_ker, map_sub, sub_eq_zero]
      exact congrArg Subtype.val (DFunLike.congr_fun hG (C.rangeRestrict x))
    have zero : B (G (C.rangeRestrict x) - x) ∈ (ker C).map B := ⟨_,vanish,rfl⟩
    rw [h, mem_bot, map_sub, sub_eq_zero] at zero
    exact (DFunLike.congr_fun hD (C.rangeRestrict x)).trans zero

theorem rankTest [FiniteDimensional ℝ P] (C : P →ₗ[ℝ] E) (B : P →ₗ[ℝ] V) :
    (∃ D : E →ₗ[ℝ] V, D.comp C = B) ↔
      finrank ℝ ((ker B).map C) + finrank ℝ (range B) = finrank ℝ (range C) := by
  rw [exactStack, ← Submodule.finrank_eq_zero, defects]
  omega

section Blocks
variable {Q : Type} (C : Q → P →ₗ[ℝ] E) (B : Q → P →ₗ[ℝ] V)

def used (S : Finset Q) : Submodule ℝ E :=
  span ℝ {y | ∃ a ∈ S, ∃ z, C a z = y}

def fits (S : Finset Q) : Prop :=
  ∃ D : E →ₗ[ℝ] V, ∀ a ∈ S, ∀ z, D (C a z) = B a z

/-- Any initial set of requests extends to a spanning family at cost
    at most the remaining label dimension, counting whole requests. -/
theorem cover [FiniteDimensional ℝ E] (A : Finset Q) :
    ∃ S : Finset Q, S.card + finrank ℝ (used C A) ≤ A.card + finrank ℝ E ∧
      ∀ a z, C a z ∈ used C S := by
  classical
  suffices ∀ n : ℕ, ∀ U : Finset Q, finrank ℝ E ≤ finrank ℝ (used C U) + n →
      ∃ S : Finset Q, S.card ≤ U.card + n ∧ ∀ a z, C a z ∈ used C S by
    obtain ⟨S,h,c⟩ := this (finrank ℝ E - finrank ℝ (used C A)) A (by omega)
    have le := (used C A).finrank_le
    exact ⟨S,by omega,c⟩
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro U hU
    by_cases done : ∀ a z, C a z ∈ used C U
    · exact ⟨U,by omega,done⟩
    push_neg at done
    obtain ⟨a,z,hz⟩ := done
    have strict : used C U < used C (insert a U) := by
      constructor
      · apply span_mono
        rintro _ ⟨b,hb,v,rfl⟩
        exact ⟨b,Finset.mem_insert_of_mem hb,v,rfl⟩
      · exact fun le => hz (le (subset_span ⟨a,Finset.mem_insert_self _ _,z,rfl⟩))
    have gt := finrank_lt_finrank_of_lt strict
    have le := (used C (insert a U)).finrank_le
    obtain ⟨S,c,all⟩ := ih (n-1) (by omega) (insert a U) (by omega)
    have ci := Finset.card_insert_le a U
    exact ⟨S,by omega,all⟩

/-- Sufficient test size with a fixed decoder for each request. -/
theorem common [FiniteDimensional ℝ E] (A : Finset Q)
    (test : ∀ S : Finset Q, S.card + finrank ℝ (used C A) ≤
      A.card + finrank ℝ E + 1 → fits C B S) :
    ∃ D : E →ₗ[ℝ] V, ∀ a z, D (C a z) = B a z := by
  classical
  obtain ⟨S,hS,hs⟩ := cover C A
  obtain ⟨D,hD⟩ := test S (by omega)
  refine ⟨D,?_⟩
  intro a z
  have ci := Finset.card_insert_le a S
  obtain ⟨D',hD'⟩ := test (insert a S) (by omega)
  have agree : Set.EqOn D D' {y | ∃ b ∈ S, ∃ v, C b v = y} := by
    rintro _ ⟨b,hb,v,rfl⟩
    exact (hD b hb v).trans (hD' b (Finset.mem_insert_of_mem hb) v).symm
  exact (eqOn_span agree (hs a z)).trans (hD' a (Finset.mem_insert_self _ _) z)

end Blocks
end
#print axioms defects
#print axioms exactStack
#print axioms rankTest
#print axioms common
end CommonCode
