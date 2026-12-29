import Mathlib.Data.Finset.Card

/-! The alphabet bound and the local switch between two test values. -/
namespace Overlap
open Finset
open scoped Classical

variable {I A : Type}

/-- If both rows have at least k elements in an alphabet of fewer than 2k,
they have a common element. -/
theorem meet (letters a b : Finset A) (k : ℕ)
    (small : letters.card < 2*k)
    (left : a ⊆ letters) (right : b ⊆ letters)
    (many : k ≤ a.card) (also : k ≤ b.card) :
    ∃ x, x ∈ a ∧ x ∈ b := by
  by_contra! h
  have disj : Disjoint a b := disjoint_left.mpr h
  have size := card_le_card (union_subset left right)
  rw [card_union_of_disjoint disj] at size
  omega

/-- A nonconstant test on the union has opposite bits in one row. -/
theorem coavailable (row : I → A → Prop) (F : A → Bool)
    (common : ∀ i j, ∃ z, row i z ∧ row j z)
    (low : ∃ i x, row i x ∧ F x = false)
    (high : ∃ j y, row j y ∧ F y = true) :
    ∃ k a b, row k a ∧ row k b ∧ F a = false ∧ F b = true := by
  obtain ⟨i, x, xi, hx⟩ := low
  obtain ⟨j, y, yj, hy⟩ := high
  obtain ⟨z, iz, jz⟩ := common i j
  cases hz : F z with
  | false => exact ⟨j, z, y, jz, yj, hz, hy⟩
  | true => exact ⟨i, x, z, xi, iz, hx, hz⟩

/-- With the two choices fixed, any repeated parent assignment transmits
the required bit at all positions of one test group simultaneously. -/
theorem simultaneous {J : Type} (parent : J → I) (test : A → Bool)
    (signal : Bool → A) (correct : ∀ b, test (signal b) = b)
    (proposed : I → A) (group : Set J) :
    (∀ j ∈ group, test (signal (test (proposed (parent j)))) = true) ↔
    (∀ j ∈ group, test (proposed (parent j)) = true) := by
  simp only [correct]

#print axioms meet
#print axioms coavailable
#print axioms simultaneous
end Overlap
