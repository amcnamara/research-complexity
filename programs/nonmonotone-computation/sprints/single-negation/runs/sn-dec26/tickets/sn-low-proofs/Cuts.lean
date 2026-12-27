import Mathlib.Data.Finset.Card

/-! Finite parts of the low-support argument. The sets in the last
theorem are missing labels, so the inclusion goes from a surviving
part of the column word to the word determined by the cross. -/
namespace LowCuts
open Finset
variable {ι : Type} [DecidableEq ι]

theorem crossed (s t u v : Finset ι) (p : ℕ)
    (c₁ : (s ∪ v).card < p) (c₂ : (u ∪ t).card < p) :
    (s ∩ t).card + (u ∩ v).card + (s ∪ t).card + (u ∪ v).card ≤
      (p-1) + (p-1) + 2 * ((s ∪ t) ∩ (u ∪ v)).card := by
  have h₁ := card_union_add_card_inter s t
  have h₂ := card_union_add_card_inter u v
  have h₃ := card_union_add_card_inter s v
  have h₄ := card_union_add_card_inter u t
  have a : s ∩ v ⊆ (s ∪ t) ∩ (u ∪ v) := by
    intro i hi
    simp only [mem_inter, mem_union] at hi ⊢
    tauto
  have b : u ∩ t ⊆ (s ∪ t) ∩ (u ∪ v) := by
    intro i hi
    simp only [mem_inter, mem_union] at hi ⊢
    tauto
  have := card_le_card a
  have := card_le_card b
  omega

theorem extraCharge (a b d x y e : Finset ι)
    (ha : x ⊆ a) (hb : y ⊆ b) :
    ((x ∪ y) \ e).card ≤ ((a ∪ b) \ d).card +
       (((x ∪ y) ∩ d) \ e).card := by
  have h : (x ∪ y) \ e ⊆ ((a ∪ b) \ d) ∪ (((x ∪ y) ∩ d) \ e) := by
    intro i hi
    have ax : i ∈ x → i ∈ a := fun t => ha t
    have by' : i ∈ y → i ∈ b := fun t => hb t
    simp only [mem_union, mem_inter, mem_sdiff] at hi ⊢
    tauto
  exact (card_le_card h).trans (card_union_le _ _)

theorem retained (d a b : Finset ι) :
    (((a ∪ b) ∩ d) \ d).card = 0 := by
  simp

theorem double (s t : Finset ι) (p : ℕ) (cross : (s ∪ t).card < p) :
    (t \ s).card ≤ p - 1 - s.card := by
  have eq : (s ∪ t) \ s = t \ s := by
    ext i
    simp only [mem_sdiff, mem_union]
    tauto
  rw [← eq, card_sdiff subset_union_left]
  omega

theorem endpoint {I : Type} (Y : I → Finset ι) (d : ℕ)
    (sep : ∀ i j, i ≠ j → (Y i ∩ Y j).card < d)
    (s t : Finset ι) (z w : I)
    (column : ∀ i ∈ Y z, i ∉ t)
    (missing : ∀ i, i ∈ Y w ↔ i ∉ s ∪ t) :
    (s ∩ Y z).card = 0 ∨ (Y z \ s).card < d := by
  by_cases h : z = w
  · subst w
    left
    apply card_eq_zero.mpr
    ext i
    simp only [mem_inter]
    constructor
    · intro hi
      obtain ⟨hs,hz⟩ := hi
      exact False.elim ((missing i).mp hz (mem_union_left _ hs))
    · simp
  · right
    have sub : Y z \ s ⊆ Y z ∩ Y w := by
      intro i hi
      obtain ⟨hz,hs⟩ := mem_sdiff.mp hi
      apply mem_inter.mpr
      refine ⟨hz, (missing i).mpr ?_⟩
      intro hu
      exact (mem_union.mp hu).elim hs (column i hz)
    exact (card_le_card sub).trans_lt (sep z w h)

#print axioms crossed
#print axioms extraCharge
#print axioms retained
#print axioms double
#print axioms endpoint
end LowCuts
