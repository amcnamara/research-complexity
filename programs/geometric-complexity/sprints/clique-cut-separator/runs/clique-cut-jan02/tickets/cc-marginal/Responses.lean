import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MarginalResponses

/-- The representative values at the second point fill its entire nonzero range. -/
theorem zero_preserved {Word Value : Type*} (zero : Value)
    (f : Word → Value) (chosen : Finset Word) (other : Finset Value)
    (hn : ∀ w ∈ chosen, f w ≠ zero)
    (distinct : Set.InjOn f (chosen : Set Word))
    (hfull : ∀ w, f w ≠ zero → f w ∈ other)
    (hcard : other.card ≤ chosen.card)
    (u : Word) (hdiff : ∀ w ∈ chosen, f w ≠ f u) :
    f u = zero := by
  classical
  have hsub : chosen.image f ⊆ other := by
    intro v hv
    obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp hv
    exact hfull w (hn w hw)
  have hEq : chosen.image f = other :=
    Finset.eq_of_subset_of_card_le hsub (by
      rw [Finset.card_image_of_injOn distinct]
      exact hcard)
  by_contra h
  have hu := hfull u h
  rw [← hEq] at hu
  obtain ⟨w, hw, e⟩ := Finset.mem_image.mp hu
  exact hdiff w hw e

/-- If the total count does not increase, every term has exactly the old size. -/
theorem full_counts {I : Type*} [Fintype I] (old new : I → ℕ)
    (h : ∀ i, old i ≤ new i) (ht : (∑ i, new i) ≤ ∑ i, old i) (j : I) :
    new j ≤ old j := by
  by_contra! hlt
  exact (not_lt_of_ge ht) (Finset.sum_lt_sum (fun i _ => h i)
    ⟨j, Finset.mem_univ j, hlt⟩)

#print axioms zero_preserved
#print axioms full_counts
end MarginalResponses
