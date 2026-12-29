import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic

namespace OpposingRequests

variable {R A : Type} [Fintype R]

/-- A scalar failure spreads across the union of intersecting products. -/
theorem union (X Y : R → A → Prop) (anchor : R → A)
    (common : ∀ i, X i (anchor i) ∧ Y i (anchor i))
    (L : R → A → ZMod 2)
    (first : ∀ t : R → A, (∀ i, X i (t i)) → ∑ i, L i (t i) = 1)
    (second : ∀ t : R → A, (∀ i, Y i (t i)) → ∑ i, L i (t i) = 1)
    (t : R → A) (both : ∀ i, X i (t i) ∨ Y i (t i)) :
    ∑ i, L i (t i) = 1 := by
  classical
  let f := fun i => if X i (t i) then t i else anchor i
  let g := fun i => if X i (t i) then anchor i else t i
  have hf : ∀ i, X i (f i) := by
    intro i
    simp only [f]
    split
    · assumption
    · exact (common i).1
  have hg : ∀ i, Y i (g i) := by
    intro i
    simp only [g]
    split
    · exact (common i).2
    · exact (both i).resolve_left (by assumption)
  have swap (i : R) :
      L i (t i) + L i (anchor i) = L i (f i) + L i (g i) := by
    by_cases h : X i (t i) <;> simp [f, g, h, add_comm]
  have sums : (∑ i, L i (t i)) + (∑ i, L i (anchor i)) =
      (∑ i, L i (f i)) + (∑ i, L i (g i)) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => swap i
  rw [first anchor (fun i => (common i).1), first f hf, second g hg] at sums
  exact add_right_cancel sums

/-- Give each different query on the positive path slots for its odd
    forms. Every failing word chooses one such slot. A coherent point
    in every pairwise union forces all those choices to be distinct. -/
theorem price {W J : Type} [Fintype W] [Fintype J]
    (rank : J → ℕ) (menus : W → R → A → Prop) (anchor : R → A)
    (common : ∀ w i, menus w i (anchor i))
    (coherent : (R → A) → Prop)
    (release : ∀ w v, w ≠ v → ∃ t, coherent t ∧
      ∀ i, menus w i (t i) ∨ menus v i (t i))
    (form : (Σ j, Fin (2 ^ (rank j - 1))) → R → A → ZMod 2)
    (sound : ∀ c t, coherent t → ∑ i, form c i (t i) = 0)
    (detect : ∀ w, ∃ c, ∀ t : R → A, (∀ i, menus w i (t i)) →
      ∑ i, form c i (t i) = 1) :
    Fintype.card W ≤ ∑ j, 2 ^ (rank j - 1) := by
  classical
  let pick := fun w => Classical.choose (detect w)
  have spec (w : W) := Classical.choose_spec (detect w)
  have inj : Function.Injective pick := by
    intro w v eq
    by_contra ne
    obtain ⟨t, good, localChoices⟩ := release w v ne
    have other : ∀ x : R → A, (∀ i, menus v i (x i)) →
        ∑ i, form (pick w) i (x i) = 1 := by
      rw [eq]
      exact spec v
    have odd := union (menus w) (menus v) anchor
      (fun i => ⟨common w i, common v i⟩) (form (pick w)) (spec w) other t localChoices
    rw [sound (pick w) t good] at odd
    exact zero_ne_one odd
  simpa only [Fintype.card_sigma, Fintype.card_fin] using Fintype.card_le_of_injective pick inj

#print axioms union
#print axioms price

end OpposingRequests
