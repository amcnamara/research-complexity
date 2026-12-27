import Finite

/-!
Pick part of a space-time partition. The price-to-volume ratio never
increases beyond the original budget, even at the last indivisible part.
-/

namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {Z : Type} {N H B k : ℕ}

def allowance (N B H k : ℕ) := B * (H+k) / (N-B)

theorem trim (j c : Z → ℕ) (s : Finset Z)
    (room : H + 1 + ∑ z ∈ s, c z ≤ ∑ z ∈ s, j z)
    (rate : N * ∑ z ∈ s, c z ≤ B * ∑ z ∈ s, j z)
    (bound : ∀ z, j z ≤ k) (lt : B < N) :
    ∃ u : Finset Z, u ⊆ s ∧ H + 1 + ∑ z ∈ u, c z ≤ ∑ z ∈ u, j z ∧
      ∑ z ∈ u, c z ≤ allowance N B H k := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases small : ∑ z ∈ s, j z ≤ H + k + ∑ z ∈ s, c z
    · refine ⟨s, Subset.rfl, room, ?_⟩
      apply (Nat.le_div_iff_mul_le (show 0 < N-B by omega)).mpr
      rw [Nat.mul_sub]
      have h := rate.trans (Nat.mul_le_mul_left B small)
      rw [Nat.mul_add] at h
      rw [Nat.mul_comm _ N, Nat.mul_comm _ B]
      omega
    have pick : ∃ z ∈ s, N * ∑ y ∈ s.erase z, c y ≤ B * ∑ y ∈ s.erase z, j y := by
      by_cases high : ∃ z ∈ s, B * j z ≤ N * c z
      · obtain ⟨z,hz,h⟩ := high
        refine ⟨z,hz,?_⟩
        rw [← add_sum_erase s c hz, ← add_sum_erase s j hz, Nat.mul_add,
          Nat.mul_add B] at rate
        omega
      have ne : s.Nonempty := nonempty_iff_ne_empty.mpr (by
        intro e
        rw [e,sum_empty,sum_empty] at room
        omega)
      obtain ⟨z,hz⟩ := ne
      refine ⟨z,hz,?_⟩
      rw [Finset.mul_sum, Finset.mul_sum]
      exact sum_le_sum fun i hi => le_of_not_ge
        (fun h => high ⟨i,mem_of_mem_erase hi,h⟩)
    obtain ⟨z,hz,h⟩ := pick
    have r : H + 1 + ∑ i ∈ s.erase z, c i ≤ ∑ i ∈ s.erase z, j i := by
      rw [← add_sum_erase s c hz, ← add_sum_erase s j hz] at small
      have := bound z
      omega
    obtain ⟨u,hu,vol,price⟩ := ih _ (erase_ssubset hz) r h
    exact ⟨u,hu.trans (erase_subset _ _),vol,price⟩

end
end Transport

#print axioms Transport.trim
