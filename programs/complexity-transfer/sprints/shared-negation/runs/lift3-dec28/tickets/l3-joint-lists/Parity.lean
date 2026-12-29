import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.SymmDiff

/-! Project the mismatch supports onto an inclusion-minimal set
whose projection omits the origin. Every unit then occurs.
Adding two units preserves an affine coset in characteristic two. -/
namespace JointParity
open Finset
open scoped symmDiff

variable {E : Type*} [DecidableEq E]

theorem unit_of_minimal (choices : Set (Finset E)) (Q : Finset E)
    (forbid : ∀ X ∈ choices, X ∩ Q ≠ ∅)
    (minimal : ∀ i ∈ Q, ∃ X ∈ choices, X ∩ Q.erase i = ∅)
    (i : E) (hi : i ∈ Q) : ∃ X ∈ choices, X ∩ Q = {i} := by
  obtain ⟨X, hx, hsmall⟩ := minimal i hi
  have sub : X ∩ Q ⊆ {i} := by
    intro j hj
    obtain ⟨hX, hQ⟩ := mem_inter.mp hj
    apply mem_singleton.mpr
    by_contra h
    have hj' := mem_inter.mpr ⟨hX, mem_erase.mpr ⟨h, hQ⟩⟩
    rw [hsmall] at hj'
    simp at hj'
  obtain ⟨j, hj⟩ := nonempty_iff_ne_empty.mpr (forbid X hx)
  have eq := mem_singleton.mp (sub hj)
  subst j
  exact ⟨X, hx, Subset.antisymm sub (singleton_subset_iff.mpr hj)⟩

theorem odd_projection (Y : Set (Finset E))
    (noEmpty : ∅ ∉ Y) (units : ∀ e, {e} ∈ Y)
    (aff : ∀ x ∈ Y, ∀ a ∈ Y, ∀ b ∈ Y, (x ∆ a) ∆ b ∈ Y)
    (S : Finset E) : S ∈ Y ↔ S.card % 2 = 1 := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with he | ⟨a, ha⟩
    · simp [he, noEmpty]
    rcases (S.erase a).eq_empty_or_nonempty with he | ⟨b, hb⟩
    · have eq : S = {a} := by
        simpa [he] using (insert_erase ha).symm
      simp [eq, units]
    have small := card_erase_lt_of_mem ha
    have tinier := card_erase_lt_of_mem hb
    have induct := ih ((S.erase a).erase b)
      (ssubset_iff_of_subset (subset_trans (erase_subset _ _) (erase_subset _ _)) |>.mpr
        ⟨a, ha, by simp⟩)
    have eq₁ : S ∆ {a} = S.erase a := by
      ext z
      by_cases h : z = a <;> simp [mem_symmDiff, h, ha, and_comm]
    have eq₂ : S.erase a ∆ {b} = (S.erase a).erase b := by
      ext z
      by_cases h : z = b <;> simp [mem_symmDiff, h, hb, and_comm]
    have exchange : S ∈ Y ↔ (S.erase a).erase b ∈ Y := by
      constructor
      · intro h
        rw [← eq₂, ← eq₁]
        exact aff S h _ (units a) _ (units b)
      · intro h
        rw [← eq₂, ← eq₁] at h
        simpa using aff _ h _ (units b) _ (units a)
    rw [exchange, induct, card_erase_of_mem hb, card_erase_of_mem ha]
    omega

theorem lower (Y : Set (Finset E)) (Q : Finset E) (r : ℕ)
    (noEmpty : ∀ X ∈ Y, X ∩ Q ≠ ∅)
    (covers : ∀ S : Finset E, S.card ≤ r → ∃ X ∈ Y, X ∩ S = ∅) :
    r < Q.card := by
  by_contra! h
  obtain ⟨X, hx, empty⟩ := covers Q h
  exact noEmpty X hx empty

#print axioms unit_of_minimal
#print axioms odd_projection
#print axioms lower
end JointParity
