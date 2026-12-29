import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range

namespace PairedExclusions
open Finset
variable {V : Type} (d : V → ℕ)

def load (S : Finset V) (j : ℕ) := (S.filter (fun v => j < d v)).card

theorem thresholds (S : Finset V) (D : ℕ) (bd : ∀ v ∈ S, d v ≤ D) :
    ∑ j ∈ range D, load d S j = ∑ v ∈ S, d v := by
  simp only [load, card_filter]
  rw [sum_comm]
  refine sum_congr rfl fun v hv => ?_
  rw [← card_filter]
  have h : (range D).filter (fun j => j < d v) = range (d v) := by
    ext j
    simp only [mem_filter, mem_range]
    exact and_iff_right_of_imp (fun hj => lt_of_lt_of_le hj (bd v hv))
  rw [h, card_range]

/-- Pay for all conflicts induced by keeping any part of the listed witness.
The integer form multiplies the per-threshold estimate by the dimension. -/
theorem charge (S Y : Finset V) (D m z : ℕ)
    (sub : Y ⊆ S) (bd : ∀ v ∈ S, d v ≤ D)
    (good : ∀ j ∈ range D, m * load d Y j ≤ z * (m + load d S j)) :
    m * ∑ v ∈ Y, d v ≤ z * (D * m + ∑ v ∈ S, d v) := by
  have h := sum_le_sum good
  rw [← mul_sum, ← mul_sum, sum_add_distrib, sum_const, card_range, Nat.nsmul_eq_mul,
    thresholds d S D bd, thresholds d Y D (fun v hv => bd v (sub hv))] at h
  exact h

/-- The neighbors need only be paid for once, even during closure. -/
theorem neighbors [DecidableEq V] (N : V → Finset V) (Y W : Finset V)
    (sub : W ⊆ Y) (deg : ∀ v ∈ Y, (N v).card ≤ d v) :
    (W.biUnion N).card ≤ ∑ v ∈ Y, d v := by
  calc
    _ ≤ (Y.biUnion N).card := card_le_card (biUnion_subset_biUnion_of_subset_left N sub)
    _ ≤ ∑ v ∈ Y, (N v).card := card_biUnion_le
    _ ≤ _ := sum_le_sum deg

end PairedExclusions
#print axioms PairedExclusions.thresholds
#print axioms PairedExclusions.charge
#print axioms PairedExclusions.neighbors
