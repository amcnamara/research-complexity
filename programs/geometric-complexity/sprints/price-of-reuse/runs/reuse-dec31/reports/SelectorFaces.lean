import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Local facts for the hour-three audit. Only the first statement uses the
existence of a point in the proposed intersection. -/
namespace SelectorFaces
open Finset

def Wins {α : Type*} (p : α → ℝ) (A : Set α) (x : α) : Prop :=
  x ∈ A ∧ ∀ y ∈ A, p x ≤ p y

theorem restrictFace {α : Type*} (p : α → ℝ) {A Q : Set α}
    (sub : Q ⊆ A) (meet : ∃ z ∈ Q, Wins p A z) (x : α) :
    Wins p Q x ↔ x ∈ Q ∧ Wins p A x := by
  obtain ⟨z, zQ, _, zmin⟩ := meet
  constructor
  · rintro ⟨xQ, xmin⟩
    exact ⟨xQ, sub xQ, fun y h => le_trans (xmin z zQ) (zmin y h)⟩
  · rintro ⟨xQ, _, xmin⟩
    exact ⟨xQ, fun y h => xmin y (sub h)⟩

/-- At a jointly minimizing tuple, each independent gap is zero. -/
theorem allComponents {ι : Type*} (S : Finset ι) (g : ι → ℝ)
    (nn : ∀ i ∈ S, 0 ≤ g i) :
    (∑ i ∈ S, g i) = 0 ↔ ∀ i ∈ S, g i = 0 :=
  sum_eq_zero_iff_of_nonneg nn

/-- Every allowable winning tuple gives the same next mask, for any
price whose full winning set is the prescribed child. -/
theorem recoverMask {α ι : Type*} (price : α → ℝ) (A : Set α)
    (Q : ι → Set α) (sub : ∀ i, Q i ⊆ A)
    (meet : ∀ i, ∃ z ∈ Q i, Wins price A z)
    (next : α → Bool) (mask : ι → Bool)
    (child : ∀ i x, x ∈ Q i → Wins price A x → next x = mask i)
    (tuple : ι → α) (win : ∀ i, Wins price (Q i) (tuple i)) :
    (fun i => next (tuple i)) = mask := by
  funext i
  obtain ⟨hQ, hA⟩ := (restrictFace price (sub i) (meet i) _).mp (win i)
  exact child i _ hQ hA

#print axioms restrictFace
#print axioms allComponents
#print axioms recoverMask
end SelectorFaces
