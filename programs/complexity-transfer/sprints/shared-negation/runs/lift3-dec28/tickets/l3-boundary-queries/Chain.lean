import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace BoundaryChain
open Finset

/-- With equality of sizes every slot contributes its time to the sum. -/
theorem counts {ι : Type*} {slots : Finset ι} {steps : Finset ℕ}
    (f : ι → ℕ) (cov : steps ⊆ slots.image f) (large : slots.card ≤ steps.card) :
    steps = slots.image f ∧ ∑ s ∈ steps, s = ∑ i ∈ slots, f i := by
  have h := card_image_le (s := slots) (f := f)
  have same := eq_of_subset_of_card_le cov (h.trans large)
  have inj : Set.InjOn f slots := card_image_iff.mp
    (le_antisymm h (large.trans (card_le_card cov)))
  exact ⟨same, by rw [same, sum_image inj]⟩

/-- Slots are two copies of each binary query row. The first array uses
first and second flips. The second uses first and last, with zero for
absent slots in either. A bit changed an odd number of times gives diff. -/
theorem sharp {ι : Type*} {slots : Finset ι} {steps : Finset ℕ}
    (f g : ι → ℕ) (zero : 0 ∉ steps)
    (forward : steps ⊆ slots.image f) (back : steps ⊆ slots.image g)
    (le : ∀ i ∈ slots, f i ≤ g i)
    (diff : ∃ i ∈ slots, f i = 0 ∨ f i < g i) :
    steps.card + 1 ≤ slots.card := by
  by_contra! big
  have a := counts f forward (by omega)
  have b := counts g back (by omega)
  obtain ⟨i, hi, missed | late⟩ := diff
  · exact zero (by rw [a.1, ← missed]; exact mem_image_of_mem _ hi)
  · have h := sum_lt_sum le ⟨i, hi, late⟩
    rw [← a.2, ← b.2] at h
    exact (lt_irrefl _) h

/-- A pure input preserved on blanking and a binary OR that falls.
If its blank record rises, some predecessor falls from blank to cross. -/
theorem blank (a₀ a₁ r₀ r₁ x : Prop) (hi : a₀) (lo : ¬(a₁ ∨ x))
    (order : a₀ ∨ r₀ → a₁ ∨ r₁) : r₁ ∧ ¬x :=
  ⟨(order (.inl hi)).resolve_left (fun h => lo (.inl h)), fun h => lo (.inr h)⟩

/-- If the other OR input is from the retained rows, then the shared
blank test transfers its earlier high to the point of the drop. -/
theorem earlier (q q' r r' e : Prop) (off : ¬e) (low : ¬r')
    (blankOrder : e ∨ r → e ∨ r') (use : q' → q ∨ r) : q' → q := by
  intro h
  exact (use h).resolve_right (fun hr => low ((blankOrder (.inr hr)).resolve_left off))

#print axioms counts
#print axioms sharp
#print axioms blank
#print axioms earlier

end BoundaryChain
