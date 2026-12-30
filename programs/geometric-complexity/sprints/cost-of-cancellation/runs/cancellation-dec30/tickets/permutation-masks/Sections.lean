import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace PermutationMasks

open Finset Module

/-- Members of P are the prefixes with one fixed target and header.
    Different choices must extend to distinct prefixes. -/
theorem branch {α β : Type} (P Q : Finset α) (next : α → Finset β)
    (k : ℕ) (enough : ∀ x ∈ P, k ≤ (next x).card)
    (extend : (Σ _ : α, β) → α)
    (maps : ∀ z ∈ P.sigma next, extend z ∈ Q)
    (inj : Set.InjOn extend (↑(P.sigma next) : Set (Σ _ : α, β))) :
    P.card * k ≤ Q.card := by
  have a := card_le_card_of_injOn extend maps inj
  rw [card_sigma] at a
  exact le_trans (by simpa using sum_le_sum enough) a

/-- At depth i there are at least q times (h-i) useful next slots.
    Keep one new independent column for each useful choice. -/
theorem abundance (v : ℕ → ℕ) (q h : ℕ) (base : v 0 = 1)
    (step : ∀ i < h, v i * (q * (h-i)) ≤ v (i+1)) :
    q^h * h.factorial ≤ v h := by
  have aux (i : ℕ) (hi : i ≤ h) :
      q^i * h.factorial ≤ v i * (h-i).factorial := by
    induction i with
    | zero => simp [base]
    | succ i ih =>
      have lt : i < h := hi
      have fac : (h-i).factorial = (h-i) * (h-(i+1)).factorial := by
        conv => lhs; rw [show h-i = (h-(i+1))+1 by omega, Nat.factorial_succ]
        rw [show h-(i+1)+1 = h-i by omega]
      have old := ih (le_of_lt lt)
      rw [fac] at old
      rw [pow_succ]
      calc
        _ = (q^i * h.factorial) * q := by ac_rfl
        _ ≤ (v i * ((h-i) * (h-(i+1)).factorial)) * q := Nat.mul_le_mul_right q old
        _ = (v i * (q * (h-i))) * (h-(i+1)).factorial := by ac_rfl
        _ ≤ _ := Nat.mul_le_mul_right _ (step i lt)
  simpa using aux h le_rfl

/-- Disjointness is needed *only* between complete messages for distinct
    targets. Label choices at different depths may reuse the same index. -/
theorem charge {α β : Type} [DecidableEq β] (A : Finset α)
    (messages : α → Finset β) (allCodes : Finset β) (h q : ℕ)
    (many : ∀ a ∈ A, q^h * h.factorial ≤ (messages a).card)
    (fits : A.biUnion messages ⊆ allCodes)
    (unique : Set.PairwiseDisjoint (↑A : Set α) messages) :
    A.card * (q^h * h.factorial) ≤ allCodes.card := by
  have bound := card_le_card fits
  rw [card_biUnion unique] at bound
  exact le_trans (by simpa using sum_le_sum many) bound

/-- If H contains the graph, taking the residual of elements of H
    recovers the entire excess as the vertical subspace in H. -/
theorem vertical {X Y : Type} [AddCommGroup X] [Module ℝ X]
    [AddCommGroup Y] [Module ℝ Y] (A : X →ₗ[ℝ] Y)
    (H : Submodule ℝ (X × Y)) (holds : ∀ x, (x, A x) ∈ H) (y : Y) :
    (∃ z ∈ H, z.2 - A z.1 = y) ↔ ((0 : X), y) ∈ H := by
  constructor
  · rintro ⟨z, hz, rfl⟩
    simpa using (show (z.1 - z.1, z.2 - A z.1) ∈ H from H.sub_mem hz (holds z.1))
  · intro hy
    exact ⟨(0,y), hy, by simp⟩

#print axioms branch
#print axioms abundance
#print axioms charge
#print axioms vertical

end PermutationMasks
