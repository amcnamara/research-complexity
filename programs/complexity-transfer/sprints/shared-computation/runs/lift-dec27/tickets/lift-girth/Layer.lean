import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
The forest step for one coefficient in the affine proof. At the current
degree, masks are unions of components. A vertex can absorb one coordinate
of the source plus contributions from higher degrees. No orientation of
the host forest or choice of a root is required.
-/

namespace LiftGirth
open Finset

variable {V E W : Type*} [Fintype E]

/-- Every nonempty edge set has a vertex incident to just one of its edges. -/
def LeafProperty (inc : W → Finset E) : Prop :=
  ∀ s : Finset E, s.Nonempty →
    ∃ w e, e ∈ s ∧ e ∈ inc w ∧ ∀ f ∈ s, f ∈ inc w → f = e

/-- The exact-degree coefficient at an edge must be empty on a large
component. A single nonzero summand must either be canceled by a second
one, meet the local output or be paid for by higher-degree terms. -/
theorem exclude_large (inc : W → Finset E) (forest : LeafProperty inc)
    (cubic : ∀ w, (inc w).card ≤ 3) (mask noise : E → Finset V)
    (answer : W → Finset V) (one : ∀ w, (answer w).card ≤ 1)
    (L : ℕ) (small : ∀ e, (noise e).card ≤ L)
    (absorb : ∀ w e, e ∈ inc w → ∀ v ∈ mask e,
      v ∈ answer w ∨ (∃ f ∈ inc w, v ∈ noise f) ∨
        ∃ f ∈ inc w, f ≠ e ∧ v ∈ mask f)
    (part : Finset V) (large : 3*L + 1 < part.card)
    (whole : ∀ e, ∀ v ∈ part, v ∈ mask e → part ⊆ mask e) :
    ∀ e, ∀ v ∈ part, v ∉ mask e := by
  classical
  intro e v hv he
  let s := univ.filter fun f => part ⊆ mask f
  have mem (f : E) : f ∈ s ↔ part ⊆ mask f := by simp [s]
  obtain ⟨w, i, hi, hw, leaf⟩ := forest s ⟨e, (mem e).mpr (whole e v hv he)⟩
  have sub : part ⊆ answer w ∪ (inc w).biUnion noise := by
    intro x hx
    rcases absorb w i hw x ((mem i).mp hi hx) with h | h | ⟨j, hj, ne, hjx⟩
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_biUnion.mpr h)
    · exact (ne (leaf j ((mem j).mpr (whole j x hx hjx)) hj)).elim
  have a := (card_le_card sub).trans (card_union_le _ _)
  have b := (card_biUnion_le_card_mul (inc w) noise L (fun f _ => small f)).trans
    (Nat.mul_le_mul_right L (cubic w))
  have c := one w
  omega

/-- One induction step, with at most d+1 components after deleting d tree edges. -/
theorem layer_bound (inc : W → Finset E) (forest : LeafProperty inc)
    (cubic : ∀ w, (inc w).card ≤ 3) (mask noise : E → Finset V)
    (answer : W → Finset V) (one : ∀ w, (answer w).card ≤ 1)
    (L : ℕ) (small : ∀ e, (noise e).card ≤ L)
    (absorb : ∀ w e, e ∈ inc w → ∀ v ∈ mask e,
      v ∈ answer w ∨ (∃ f ∈ inc w, v ∈ noise f) ∨
        ∃ f ∈ inc w, f ≠ e ∧ v ∈ mask f)
    (d : ℕ) (parts : Finset (Finset V)) (few : parts.card ≤ d+1)
    (cover : ∀ v, ∃ p ∈ parts, v ∈ p)
    (whole : ∀ p ∈ parts, ∀ e, ∀ v ∈ p, v ∈ mask e → p ⊆ mask e) :
    ∀ e, (mask e).card ≤ (d+1)*(3*L+1) := by
  classical
  let keep := parts.filter fun p => p.card ≤ 3*L+1
  intro e
  have sub : mask e ⊆ keep.biUnion id := by
    intro v hv
    obtain ⟨p, hp, h⟩ := cover v
    have size : p.card ≤ 3*L+1 := by
      by_contra! lg
      exact exclude_large inc forest cubic mask noise answer one L small absorb
        p lg (whole p hp) e v h hv
    exact mem_biUnion.mpr ⟨p, mem_filter.mpr ⟨hp, size⟩, h⟩
  have count : keep.card ≤ d+1 := (card_filter_le _ _).trans few
  exact (card_le_card sub).trans
    ((card_biUnion_le_card_mul keep id (3*L+1) (fun _ h => (mem_filter.mp h).2)).trans
      (Nat.mul_le_mul_right _ count))

/-- A selected suffix parity and the next one give exactly one source
defect. With a disabled selector, the two bits both vanish. -/
theorem chain (on d tail : Bool) :
    xor (if on then xor d tail else false) (if on then tail else false) =
      if on then d else false := by
  cases on <;> cases d <;> cases tail <;> rfl

#print axioms exclude_large
#print axioms layer_bound
#print axioms chain

end LiftGirth
