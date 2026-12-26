import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card

/-! Embed a given increasing predicate on one slice at a prescribed total
acceptance count. On incomparable inputs only a numeric threshold is needed. -/
namespace ShareDensity
open Finset
open scoped Classical

variable {α : Type*} (code : α → ℕ)

theorem cutoff (inj : Function.Injective code) (s : Finset α) (k : ℕ)
    (bound : k ≤ s.card) : ∃ c, (s.filter fun x => c ≤ code x).card = k := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases full : k = s.card
    · exact ⟨0, by simp [full]⟩
    obtain ⟨x, hx, least⟩ := exists_min_image s code
      (card_pos.mp (by omega))
    have e := card_erase_add_one hx
    obtain ⟨c, hc⟩ := ih (s.erase x) (erase_ssubset hx) (by omega)
    refine ⟨max c (code x + 1), ?_⟩
    have eq : (s.filter fun y => max c (code x + 1) ≤ code y) =
        ((s.erase x).filter fun y => c ≤ code y) := by
      ext y
      simp only [mem_filter, mem_erase, max_le_iff]
      constructor
      · rintro ⟨hy, hb, ht⟩
        refine ⟨⟨?_, hy⟩, hb⟩
        rintro rfl
        omega
      · rintro ⟨⟨hne, hy⟩, hb⟩
        have le := least y hy
        have ne : code y ≠ code x := fun h => hne (inj h)
        exact ⟨hy, hb, by omega⟩
    exact eq.symm ▸ hc

variable (P Q H : α → Prop)

def embed (c : ℕ) (x : α) : Prop :=
  (P x ∧ (Q x ∨ H x)) ∨ (Q x ∧ c ≤ code x)

theorem embed_count [Fintype α] (inj : Function.Injective code) (target : ℕ)
    (lo : (univ.filter P).card ≤ target) (hi : target ≤ (univ.filter Q).card) :
    ∃ c, (univ.filter (embed code P Q H c)).card = target := by
  let base := univ.filter (fun x => P x ∧ (Q x ∨ H x))
  let free := univ.filter (fun x => ¬P x ∧ Q x)
  have dis : Disjoint base free := by
    rw [disjoint_left]
    intro x hx hy
    exact (mem_filter.mp hy).2.1 (mem_filter.mp hx).2.1
  have below : base.card ≤ target := by
    apply le_trans _ lo
    apply card_le_card
    intro x hx
    exact mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hx).2.1⟩
  have above : target ≤ base.card + free.card := by
    rw [← card_union_of_disjoint dis]
    apply le_trans hi
    apply card_le_card
    intro x hx
    have hq := (mem_filter.mp hx).2
    apply mem_union.mpr
    by_cases hp : P x
    · exact Or.inl (mem_filter.mpr ⟨mem_univ _, hp, Or.inl hq⟩)
    · exact Or.inr (mem_filter.mpr ⟨mem_univ _, hp, hq⟩)
  obtain ⟨c, hc⟩ := cutoff code inj free (target - base.card) (by omega)
  refine ⟨c, ?_⟩
  have eq : univ.filter (embed code P Q H c) =
      base ∪ (free.filter fun x => c ≤ code x) := by
    ext x
    by_cases hp : P x <;> by_cases hq : Q x <;> simp [base, free, embed, hp, hq]
  rw [eq, card_union_of_disjoint (dis.mono_right (filter_subset _ free)), hc]
  omega

theorem fixed (c : ℕ) (x : α) (hp : P x) (hq : ¬ Q x) :
    embed code P Q H c x ↔ H x := by simp [embed, hp, hq]

theorem increasing [Preorder α] (c : ℕ) (ec : Monotone code) (ep : Monotone P)
    (eq : Monotone Q) (eh : Monotone H) : Monotone (embed code P Q H c) := by
  intro x y hxy
  rintro (⟨hp, hq | hh⟩ | ⟨hq, he⟩)
  · exact Or.inl ⟨ep hxy hp, Or.inl (eq hxy hq)⟩
  · exact Or.inl ⟨ep hxy hp, Or.inr (eh hxy hh)⟩
  · exact Or.inr ⟨eq hxy hq, he.trans (ec hxy)⟩

#print axioms cutoff
#print axioms embed_count
#print axioms fixed
#print axioms increasing
end ShareDensity
