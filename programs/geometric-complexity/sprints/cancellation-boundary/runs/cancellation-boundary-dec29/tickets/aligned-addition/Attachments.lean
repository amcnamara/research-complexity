import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Reveal vectors from the tail of a list. Count each dependency modulo
a fixed observation space, including dependencies on previously seen vectors. -/
namespace AttachmentTest

open Module
open scoped Classical
noncomputable section

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

def generated (K : Type*) [Field K] [Module K V] : List V → Submodule K V
  | [] => ⊥
  | v :: vs => generated K vs ⊔ Submodule.span K {v}

def dependencies (U : Submodule K V) : List V → ℕ
  | [] => 0
  | v :: vs => dependencies U vs + if v ∈ U ⊔ generated K vs then 1 else 0

lemma oneStep (U : Submodule K V) (v : V) :
    finrank K ↥(U ⊔ Submodule.span K {v}) + (if v ∈ U then 1 else 0) =
      finrank K U + 1 := by
  by_cases h : v ∈ U
  · rw [if_pos h, sup_eq_left.mpr ((Submodule.span_singleton_le_iff_mem v U).mpr h)]
  · have hs : U < U ⊔ Submodule.span K {v} := by
      refine lt_of_le_of_ne le_sup_left ?_
      intro he
      exact h ((Submodule.span_singleton_le_iff_mem v U).mp (le_trans le_sup_right he.ge))
    have lower := Submodule.finrank_lt_finrank_of_lt hs
    have upper := U.finrank_add_le_finrank_add_finrank (Submodule.span K {v})
    have hv : v ≠ 0 := fun he => h (he.symm ▸ U.zero_mem)
    rw [finrank_span_singleton hv] at upper
    rw [if_neg h]
    omega

lemma telescope (U : Submodule K V) (vs : List V) :
    finrank K ↥(U ⊔ generated K vs) + dependencies U vs = finrank K U + vs.length := by
  induction vs with
  | nil => rw [generated, dependencies, sup_bot_eq, List.length_nil]
  | cons v vs ih =>
    rw [generated, dependencies, ← sup_assoc, List.length_cons]
    have h := oneStep (U ⊔ generated K vs) v
    omega

theorem count (U : Submodule K V) (vs : List V)
    (h : finrank K (generated K vs) = vs.length) :
    finrank K ↥(U ⊓ generated K vs) = dependencies U vs := by
  have ha := U.finrank_sup_add_finrank_inf_eq (generated K vs)
  have hb := telescope U vs
  omega

#print axioms AttachmentTest.count
end
end AttachmentTest
