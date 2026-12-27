import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card

/- Each witness selects exactly one local entry at each site. Local tuples of
different lengths can be encoded with site tags in the common type R. -/
namespace StateSumMask

open Finset
open scoped Classical

variable {A I R : Type*} [Fintype A] [Fintype I]
variable (row : A → I → R)

noncomputable def live (X : I → R → Prop) : Finset A :=
  univ.filter fun a => ∀ i, X i (row a i)

theorem mem_live {a : A} {X : I → R → Prop} :
    a ∈ live row X ↔ ∀ i, X i (row a i) := by simp [live]

/-- Deleting entries can isolate two witnesses even if other pairs recombine. -/
theorem isolate_two (inj : Function.Injective row) {X : I → R → Prop}
    (h : 1 < (live row X).card) :
    ∃ Y : I → R → Prop, (∀ i r, Y i r → X i r) ∧ (live row Y).card = 2 := by
  obtain ⟨a, ha, d, hd, had⟩ := one_lt_card.mp h
  let diff := fun b => univ.filter (fun i => row a i ≠ row b i)
  obtain ⟨b, hb, hmin⟩ := exists_min_image ((live row X).erase a)
    (fun b => (diff b).card) ⟨d, mem_erase.mpr ⟨Ne.symm had, hd⟩⟩
  obtain ⟨hne, hbX⟩ := mem_erase.mp hb
  let Y := fun i r => r = row a i ∨ r = row b i
  have sub : ∀ i r, Y i r → X i r := by
    intro i r hr
    rcases hr with rfl | rfl
    · exact (mem_live row).mp ha i
    · exact (mem_live row).mp hbX i
  have pair : live row Y = {a, b} := by
    ext c
    rw [mem_insert, mem_singleton, mem_live]
    constructor
    · intro hc
      by_cases hca : c = a
      · exact Or.inl hca
      right
      have hcX : c ∈ live row X := (mem_live row).mpr fun i => sub i _ (hc i)
      have hle := hmin c (mem_erase.mpr ⟨hca, hcX⟩)
      have hs : diff c ⊆ diff b := by
        intro i hi
        have hi' := (mem_filter.mp hi).2
        have eq : row c i = row b i := (hc i).resolve_left (Ne.symm hi')
        exact mem_filter.mpr ⟨mem_univ _, eq ▸ hi'⟩
      have he := eq_of_subset_of_card_le hs hle
      apply inj
      funext i
      rcases hc i with e | e
      · by_contra hcb
        have hi : i ∈ diff b := mem_filter.mpr ⟨mem_univ _, e ▸ hcb⟩
        rw [← he] at hi
        exact (mem_filter.mp hi).2 e.symm
      · exact e
    · rintro (rfl | rfl) i
      · exact Or.inl rfl
      · exact Or.inr rfl
  exact ⟨Y, sub, by rw [pair, card_pair (Ne.symm hne)]⟩

/-- Uniform parity/support agreement on a downward closed family of masks. -/
theorem agreement_iff (inj : Function.Injective row)
    (legal : (I → R → Prop) → Prop)
    (closed : ∀ X Y, legal X → (∀ i r, Y i r → X i r) → legal Y) :
    (∀ X, legal X → ((live row X).card % 2 = 1 ↔ 0 < (live row X).card)) ↔
    (∀ X, legal X → (live row X).card ≤ 1) := by
  constructor
  · intro agree X hx
    by_contra! bad
    obtain ⟨Y, sub, two⟩ := isolate_two row inj bad
    have absurd := agree Y (closed X Y hx sub)
    rw [two] at absurd
    exact (by decide : ¬ (2 % 2 = (1 : ℕ) ↔ 0 < (2 : ℕ))) absurd
  · intro unique X hx
    have := unique X hx
    omega

#print axioms isolate_two
#print axioms agreement_iff
end StateSumMask
