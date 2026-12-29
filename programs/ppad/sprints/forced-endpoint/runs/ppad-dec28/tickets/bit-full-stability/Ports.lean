import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace DensePorts
open Finset

/- The slots are actual extra input ports. One further slot is virtual
   and reserved for immediate sources of the final binary. -/
variable {I P : Type} [DecidableEq I] [DecidableEq P]

def weight (target : Finset I) (i : I) : ℕ := if i ∈ target then 2 else 1

theorem capacity (active target : Finset I) (slots : Finset P) (bill : I → P)
    (within : ∀ i ∈ active, bill i ∈ slots)
    (alone : ∀ i ∈ active, i ∈ target → ∀ j ∈ active, bill i = bill j → i = j)
    (two : ∀ p ∈ slots, (active.filter (fun i => bill i = p)).card ≤ 2) :
    active.card + (active ∩ target).card ≤ 2 * slots.card := by
  have one (p) (hp : p ∈ slots) :
      (∑ i ∈ active.filter (fun i => bill i = p), weight target i) ≤ 2 := by
    by_cases h : ∃ i ∈ active, i ∈ target ∧ bill i = p
    · obtain ⟨i, hi, ht, he⟩ := h
      have eq : active.filter (fun j => bill j = p) = {i} := by
        ext j
        rw [mem_singleton, mem_filter]
        constructor
        · rintro ⟨hj, e⟩
          exact (alone i hi ht j hj (he.trans e.symm)).symm
        · rintro rfl
          exact ⟨hi, he⟩
      simp [eq, weight, ht]
    · have each : ∀ i ∈ active.filter (fun i => bill i = p), weight target i = 1 := by
        intro i hi
        obtain ⟨ha, e⟩ := mem_filter.mp hi
        have nt : i ∉ target := fun ht => h ⟨i, ha, ht, e⟩
        simp [weight, nt]
      rw [sum_congr rfl each]
      simpa using two p hp
  have mass : (∑ i ∈ active, weight target i) =
      active.card + (active ∩ target).card := by
    have expand : ∀ i, weight target i = 1 + if i ∈ target then 1 else 0 := by
      intro i
      by_cases h : i ∈ target <;> simp [weight,h]
    have eq : active.filter (fun i => i ∈ target) = active ∩ target := by ext; simp
    simp_rw [expand]
    rw [sum_add_distrib, ← card_filter, eq]
    simp
  rw [← mass]
  calc
    _ = ∑ p ∈ slots, ∑ i ∈ active.filter (fun i => bill i = p), weight target i := by
      simp only [sum_filter]
      rw [sum_comm]
      apply sum_congr rfl
      intro i hi
      simp [within i hi]
    _ ≤ ∑ _ ∈ slots, 2 := sum_le_sum one
    _ = 2 * slots.card := by simp [Nat.mul_comm]

/-- The cost on unobserved wires is still paid exactly once. -/
theorem price (active targeted k a holes slots gates : ℕ)
    (coverage : 2*k ≤ active + holes)
    (queried : a ≤ targeted + holes)
    (budget : slots + gates + active = 2*gates + 2)
    (load : active + targeted ≤ 2*slots) :
    6*k + a ≤ 2*gates + 4 + 4*holes := by omega

#print axioms capacity
#print axioms price
end DensePorts
