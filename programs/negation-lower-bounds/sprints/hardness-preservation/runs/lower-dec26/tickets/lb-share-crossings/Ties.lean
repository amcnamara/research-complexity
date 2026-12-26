import Mathlib.Data.Finset.Card
import Mathlib.Order.Monotone.Basic

namespace CrossingRepair

variable {α β : Type*} [PartialOrder α]

/-- A fixed free set allows two directions of change on the pivotal part.
An insertion takes the whole upward closure. A deletion is permitted
only at an internal minimum where the lower section vanishes. -/
def sectionAt (lo hi : α → Prop) (old : Prop) (ins del : α → Prop) (x : α) : Prop :=
  lo x ∨ (hi x ∧ old ∧ ¬del x) ∨ ∃ a, ins a ∧ a ≤ x

theorem sectionOrdered (lo hi : α → Prop) (old : Prop) (ins del : α → Prop)
    (ml : Monotone lo) (mh : Monotone hi) (bounds : ∀ x, lo x → hi x)
    (adds : ∀ x, ins x → hi x)
    (mins : ∀ x, del x → ∀ y, y ≤ x → hi y → y = x) :
    Monotone (sectionAt lo hi old ins del) ∧
      ∀ x, (lo x → sectionAt lo hi old ins del x) ∧
        (sectionAt lo hi old ins del x → hi x) := by
  constructor
  · intro x y xy good
    rcases good with l | ⟨h, ho, nd⟩ | ⟨z, i, zx⟩
    · exact Or.inl (ml xy l)
    · refine Or.inr (Or.inl ⟨mh xy h, ho, fun dy => nd ?_⟩)
      rwa [mins y dy x xy h]
    · exact Or.inr (Or.inr ⟨z, i, zx.trans xy⟩)
  · intro x
    refine ⟨Or.inl, ?_⟩
    rintro (l | ⟨h, _⟩ | ⟨y, i, yx⟩)
    · exact bounds x l
    · exact h
    · exact mh yx (adds y i)

/-- It is enough for the tie sections to lie between the two extremes.
They need not be chosen in any common order among themselves. -/
def tier (lo hi : α → Prop) (k : ℕ) (s : Finset β → α → Prop)
    (a : Finset β) (x : α) : Prop :=
  if a.card < k then lo x else if k < a.card then hi x else s a x

theorem tiersOrdered (lo hi : α → Prop) (k : ℕ) (s : Finset β → α → Prop)
    (ml : Monotone lo) (mh : Monotone hi) (mt : ∀ a, Monotone (s a))
    (sand : ∀ a x, (lo x → s a x) ∧ (s a x → hi x))
    {a b : Finset β} {x y : α} (ab : a ⊆ b) (xy : x ≤ y) :
    tier lo hi k s a x → tier lo hi k s b y := by
  have le := Finset.card_le_card ab
  have sub (z : α) (hz : lo z) := (sand a z).2 ((sand a z).1 hz)
  unfold tier
  split
  · intro l
    have ly := ml xy l
    split
    · exact ly
    · split
      · exact sub y ly
      · exact (sand b y).1 ly
  · split
    · rw [if_neg (by omega : ¬b.card < k), if_pos (by omega : k < b.card)]
      exact mh xy
    · rw [if_neg (by omega : ¬b.card < k)]
      split
      · exact fun h => mh xy ((sand a x).2 h)
      · have eq := Finset.eq_of_subset_of_card_le ab (by omega)
        subst b
        exact mt a xy

#print axioms sectionOrdered
#print axioms tiersOrdered
end CrossingRepair
