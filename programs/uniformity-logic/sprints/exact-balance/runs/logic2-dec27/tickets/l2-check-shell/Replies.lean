import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace ReviewShell
open Finset

-- At one data length let A/U be an arbitrary fraction. A readout error
-- above 2/q witnesses one of two forced grid replies gone wrong.
theorem wrongReply (U A q d : ℕ) (yes : ℕ → Prop)
    (valid : A ≤ U) (top : d < q)
    (last : 0 < d → yes d)
    (maximal : ∀ i, 0 < i → i < q → yes i → i ≤ d)
    (err : d*U + 2*U < q*A ∨ q*A + 2*U < d*U) :
    ∃ i, 0 < i ∧ i < q ∧
      ((¬ yes i) ∧ (i+1)*U ≤ q*A ∨ yes i ∧ q*A + U ≤ i*U) := by
  rcases err with low | high
  · have less : d+1 < q := by
      by_contra h
      have br := Nat.mul_le_mul_right U (show q ≤ d+1 by omega)
      rw [Nat.add_mul, one_mul] at br
      have ar := Nat.mul_le_mul_left q valid
      omega
    refine ⟨d+1, by omega, less, Or.inl ⟨?_, ?_⟩⟩
    · intro y
      have h := maximal _ (by omega) less y
      omega
    · rw [show d+1+1 = d+2 by omega, Nat.add_mul]
      exact le_of_lt low
  · have pos : 0 < d := by
      by_contra h
      rw [show d = 0 by omega, zero_mul] at high
      omega
    exact ⟨d, pos, top, Or.inr ⟨last pos, by omega⟩⟩

-- A single error at the query length may witness many failed thresholds.
-- Count that length only once. The target at 8*N is admitted separately.
theorem pullback (bad first nextShell : Finset ℕ) (N : ℕ)
    (R : ∀ r ∈ bad, N ≤ r ∧ r < 2*N)
    (regular : ∀ r ∈ bad, r+1 < 2*N → 4*(r+1) ∈ first)
    (edge : ∀ r ∈ bad, r+1 = 2*N → 4*(r+1) ∈ nextShell) :
    bad.card ≤ first.card + nextShell.card := by
  let f : ℕ → ℕ := fun r => 4*(r+1)
  have inj : Set.InjOn f (bad : Set ℕ) := by
    intro r _ s _ h
    dsimp [f] at h
    omega
  have sub : bad.image f ⊆ first ∪ nextShell := by
    intro l hl
    obtain ⟨r, hr, rfl⟩ := mem_image.mp hl
    have h := (R r hr).2
    by_cases lt : r+1 < 2*N
    · exact mem_union.mpr (Or.inl (regular r hr lt))
    · exact mem_union.mpr (Or.inr (edge r hr (by omega)))
  rw [← card_image_of_injOn inj]
  exact (card_le_card sub).trans (card_union_le _ _)

#print axioms wrongReply
#print axioms pullback
end ReviewShell
