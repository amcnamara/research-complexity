import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Vote balance with a randomly transformed input. -/
namespace GuardSliding

open Finset

/-- Every retained-edge count occurs once with each sign in the two lists. -/
theorem balance {ι : Type} (s : Finset ι) (w z d : ι → ℕ) (n : ℕ)
    (h : ∀ i ∈ s, w i ≤ n) :
    (∑ i ∈ s, (w i + d i * z i)) + (∑ i ∈ s, (n - w i)) =
    s.card * n + ∑ i ∈ s, d i * z i := by
  rw [← sum_add_distrib, ← sum_const_nat (s := s) (m := n) (f := fun _ => n)
    (by intros; rfl), ← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  rw [add_right_comm, Nat.add_sub_of_le (h i hi)]

/-- Conservative yes margin if each selected threshold retains a witness
    with probability at least 3/4. Z is the expected extra number of yes votes. -/
theorem margin (base bonus Z : ℝ) (h : 3 * bonus ≤ 4 * Z) :
    bonus / 2 ≤ 2 * (base + Z) - (2 * base + bonus) := by
  linarith

/-- A preserved clique in a subgraph suffices. -/
theorem keepsWitness {E : Type} (witness : Set (Set E)) (x z : Set E)
    (sub : z ⊆ x) (stable : ∀ K ∈ witness, K ⊆ x → K ⊆ z) :
    (∃ K ∈ witness, K ⊆ z) ↔ ∃ K ∈ witness, K ⊆ x := by
  constructor
  · rintro ⟨K, hK, hz⟩
    exact ⟨K, hK, hz.trans sub⟩
  · rintro ⟨K, hK, hx⟩
    exact ⟨K, hK, stable K hK hx⟩

#print axioms balance
#print axioms margin
#print axioms keepsWitness

end GuardSliding
