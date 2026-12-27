import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A query may cross arbitrarily many visits. Its copied fragments have
the original values. Only selected owners with few intervals use
individual extensions. All others use a single common word.
-/

namespace VisitCharge

open Finset

variable {A P E W : Type*}

/-- Sum over all query and packet incidences. -/
theorem ranks (a : Finset A) (v : A → ℕ) (s q V : ℕ)
    (total : ∑ i ∈ a, v i ≤ 2 * V) :
    #(a.filter fun i => s < 2 * q * v i) * s ≤ 4 * q * V := by
  let paid := a.filter fun i => s < 2 * q * v i
  calc
    _ = ∑ _i ∈ paid, s := by simp [paid]
    _ ≤ ∑ i ∈ paid, 2 * q * v i :=
      sum_le_sum fun _ hi => (mem_filter.mp hi).2.le
    _ = 2 * q * ∑ i ∈ paid, v i := (mul_sum ..).symm
    _ ≤ 2 * q * (2 * V) := Nat.mul_le_mul_left _ <|
      (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)).trans total
    _ = _ := by rw [← Nat.mul_assoc, Nat.mul_right_comm 2 q 2]

variable [DecidableEq P] [DecidableEq E] [DecidableEq W]

/-- Edges between consecutive positions with a change into or out of p. -/
def boundary (e : Finset E) (l r : E → P) (p : P) : Finset E :=
  e.filter fun i => l i ≠ r i ∧ (l i = p ∨ r i = p)

/-- Only the owners in active use their own extensions. An owner with
one interval contributes at most two boundary edges, also if the
interval touches the common prefix. -/
theorem changes (e : Finset E) (l r : E → P) (active : Finset P) (v : P → ℕ)
    (pick : P → W) (base : W) (s q : ℕ) (hq : 0 < q) (few : #active ≤ q)
    (ends : ∀ p ∈ active, #(boundary e l r p) ≤ 2 * v p)
    (light : ∀ p ∈ active, 2 * q * v p ≤ s)
    (other : ∀ p, p ∉ active → pick p = base) :
    #(e.filter fun i => pick (l i) ≠ pick (r i)) ≤ s := by
  have cover : e.filter (fun i => pick (l i) ≠ pick (r i)) ⊆ active.biUnion (boundary e l r) := by
    intro i hi
    obtain ⟨he, hne⟩ := mem_filter.mp hi
    have h : l i ≠ r i := fun h => hne (congrArg pick h)
    apply mem_biUnion.mpr
    by_cases hl : l i ∈ active
    · exact ⟨l i, hl, mem_filter.mpr ⟨he, h, Or.inl rfl⟩⟩
    by_cases hr : r i ∈ active
    · exact ⟨r i, hr, mem_filter.mpr ⟨he, h, Or.inr rfl⟩⟩
    exact (hne ((other _ hl).trans (other _ hr).symm)).elim
  have per (p : P) (hp : p ∈ active) : #(boundary e l r p) ≤ s / q := by
    apply (ends p hp).trans
    rw [Nat.le_div_iff_mul_le hq, Nat.mul_right_comm]
    exact light p hp
  exact (card_le_card cover).trans <|
    (card_biUnion_le_card_mul active (boundary e l r) (s / q) per).trans <|
      (Nat.mul_le_mul_right _ few).trans (Nat.mul_div_le s q)

#print axioms ranks
#print axioms changes

end VisitCharge
