import Mathlib.Data.Finset.Card
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Fintype.EquivFin
namespace CommonCorrection
open Module Submodule Set

variable {ι F V : Type*} [Field F] [AddCommGroup V] [Module F V]

/-- A short independent subfamily witnesses excess rank. The local
    hypothesis tests every choice of distinct labels in one layer. -/
theorem layer [Finite ι] (x : ι → V) (l : ℕ)
    (h : ∀ f : Fin (l+1) ↪ ι, finrank F (span F (range (x ∘ f))) ≤ l) :
    finrank F (span F (range x)) ≤ l := by
  obtain ⟨κ,a,ha,he,hi⟩ := exists_linearIndependent' F x
  letI : Finite κ := Finite.of_injective a ha
  letI := Fintype.ofFinite κ
  rw [← he,finrank_span_eq_card hi]
  by_contra! ht
  have hk : Fintype.card (Fin (l+1)) ≤ Fintype.card κ := by simpa using ht
  obtain ⟨g⟩ := Function.Embedding.nonempty_of_card_le hk
  let f : Fin (l+1) ↪ ι := g.trans ⟨a,ha⟩
  have hb : LinearIndependent F (x ∘ f) := hi.comp g g.injective
  have hr := h f
  rw [finrank_span_eq_card hb,Fintype.card_fin] at hr
  omega

/-- Charge the spread of accumulated changes by one local rank per layer. -/
theorem accumulate [FiniteDimensional F V] (B : ι → Submodule F V)
    (l : ℕ) (h : ∀ i, finrank F (B i) ≤ l) (s : Finset ι) :
    finrank F (⨆ i ∈ s, B i : Submodule F V) ≤ s.card * l := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.iSup_insert, Finset.card_insert_of_not_mem hi, add_mul, one_mul]
    have he := Submodule.finrank_sup_add_finrank_inf_eq (B i) (⨆ j ∈ s, B j)
    have hu := h i
    omega

#print axioms layer
#print axioms accumulate
end CommonCorrection
