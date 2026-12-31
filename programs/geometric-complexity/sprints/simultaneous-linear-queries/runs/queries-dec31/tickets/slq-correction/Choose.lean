import Mathlib.Data.Finset.Card
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace CommonCorrection
open Finset Module

variable {ι F V : Type*} [DecidableEq ι] [Field F] [AddCommGroup V]
  [Module F V] [FiniteDimensional F V]

noncomputable def total (b : ι → Submodule F V) (s : Finset ι) : Submodule F V :=
  ⨆ i ∈ s, b i

def budget (c d : ℕ) (b : ι → Submodule F V) (s : Finset ι) : Prop :=
  ∀ t ⊆ s, t.card ≤ c + d * finrank F (total b t)

/-- Replace a sum of two options by a single option, simultaneously
    preserving every cardinality constraint. -/
theorem split (s : Finset ι) (i : ι) (b : ι → Submodule F V)
    (x y : Submodule F V) (he : b i = x ⊔ y) (c d : ℕ) (h : budget c d b s) :
    budget c d (Function.update b i x) s ∨ budget c d (Function.update b i y) s := by
  by_contra! hn
  unfold budget at hn
  push_neg at hn
  obtain ⟨⟨A,ha,ha'⟩,B,hb,hb'⟩ := hn
  let X := total (Function.update b i x) A
  let Y := total (Function.update b i y) B
  have hi (z : Submodule F V) (T : Finset ι) (ht : T ⊆ s)
      (bad : c + d * finrank F (total (Function.update b i z) T) < T.card) :
      i ∈ T := by
    by_contra hni
    have e : total (Function.update b i z) T = total b T := by
      unfold total
      apply iSup_congr
      intro j
      apply iSup_congr
      intro hj
      have hn : j ≠ i := fun e => hni (e ▸ hj)
      simp [hn]
    rw [e] at bad
    exact (not_lt_of_ge (h _ ht)) bad
  have ia := hi x A ha ha'
  have ib := hi y B hb hb'
  have hu : total b (A ∪ B) ≤ X ⊔ Y := by
    refine iSup_le fun j => iSup_le fun hj => ?_
    by_cases e : j = i
    · subst j
      rw [he]
      apply sup_le_sup
      · exact le_iSup₂_of_le i ia (by simp)
      · exact le_iSup₂_of_le i ib (by simp)
    · rcases mem_union.mp hj with hj|hj
      · apply le_sup_of_le_left
        exact le_iSup₂_of_le j hj (by simp [e])
      · apply le_sup_of_le_right
        exact le_iSup₂_of_le j hj (by simp [e])
  have hl : total b ((A ∩ B).erase i) ≤ X ⊓ Y := by
    refine iSup_le fun j => iSup_le fun hj => ?_
    obtain ⟨he',ht⟩ := mem_erase.mp hj
    obtain ⟨h1,h2⟩ := mem_inter.mp ht
    apply le_inf
    · exact le_iSup₂_of_le j h1 (by simp [he'])
    · exact le_iSup₂_of_le j h2 (by simp [he'])
  have hd := Nat.mul_le_mul_left d (Nat.add_le_add
    (Submodule.finrank_mono hu) (Submodule.finrank_mono hl))
  rw [Submodule.finrank_sup_add_finrank_inf_eq, Nat.mul_add, Nat.mul_add] at hd
  have h1 := h _ (union_subset ha hb)
  have h2 := h ((A ∩ B).erase i) ((erase_subset _ _).trans (inter_subset_left.trans ha))
  have h3 := card_union_add_card_inter A B
  have h4 := card_erase_of_mem (mem_inter.mpr ⟨ia,ib⟩)
  have h5 := card_pos.mpr (show (A ∩ B).Nonempty from ⟨i,mem_inter.mpr ⟨ia,ib⟩⟩)
  change c + d * finrank F X < A.card at ha'
  change c + d * finrank F Y < B.card at hb'
  omega

#print axioms split
end CommonCorrection

namespace CommonCorrection
open Finset Module
variable {ι F V : Type*} [DecidableEq ι] [Field F] [AddCommGroup V]
  [Module F V] [FiniteDimensional F V]

theorem chooseAll (s : Finset ι) (c d : ℕ)
    (x y : ι → Submodule F V) (T : Finset ι) (b : ι → Submodule F V)
    (he : ∀ i ∈ T, b i = x i ⊔ y i) (h : budget c d b s) :
    ∃ a, budget c d a s ∧ (∀ i ∈ T, a i = x i ∨ a i = y i) ∧
          ∀ i ∉ T, a i = b i := by
  induction T using Finset.induction_on generalizing b with
  | empty => exact ⟨b,h,by simp,by simp⟩
  | @insert j T hj ih =>
    have h0 := split s j b (x j) (y j) (he j (mem_insert_self _ _)) c d h
    obtain ⟨w,hw,hb⟩ : ∃ w, (w = x j ∨ w = y j) ∧ budget c d (Function.update b j w) s := by
      rcases h0 with hl|hr
      · exact ⟨x j,Or.inl rfl,hl⟩
      · exact ⟨y j,Or.inr rfl,hr⟩
    have hh : ∀ i ∈ T, Function.update b j w i = x i ⊔ y i := by
      intro i hi
      have hn : i ≠ j := fun e => hj (e ▸ hi)
      simpa [hn] using he i (mem_insert_of_mem hi)
    obtain ⟨a,ha,hh',hk⟩ := ih _ hh hb
    refine ⟨a,ha,?_,?_⟩
    · intro i hi
      rcases mem_insert.mp hi with rfl|h'
      · rw [hk _ hj,Function.update_self]
        exact hw
      · exact hh' i h'
    · intro i hi
      simp only [mem_insert,not_or] at hi
      rw [hk _ hi.2]
      simp [hi.1]

#print axioms chooseAll
end CommonCorrection
