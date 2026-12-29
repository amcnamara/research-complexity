import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SharedColumns

open Finset

/-- Every forced row in a monotone proof can be placed in the word.
    Two differing tuples can cost one extra port at a touched row. -/
def doubleRow (x y : Bool) (first second : Prop) : Prop :=
  x ≠ y ∧ first ∧ second

/-- On a matching link used exclusively on opposite sides at the first word,
    only one endpoint can be doubled after either substitution. -/
theorem one_extra {x y : Bool} {a b c d : Prop}
    (exclusive : ¬ b ∨ ¬ c) :
    ¬ (doubleRow x y a c ∧ doubleRow x y b d) := by
  rintro ⟨⟨_, _, hc⟩, ⟨_, hb, _⟩⟩
  exact exclusive.elim (fun h => h hb) (fun h => h hc)

/-- Two hybrids have to cover the endpoints, and neither can force
    incompatible singleton bits. Here the first word supplies the first
    endpoint only on the left, and the second endpoint only on the right. -/
theorem both_shared {a b c d : Prop}
    (noMissingLeft : a) (noMissingRight : d)
    (noConflictLR : ¬ (¬ c ∧ d)) (noConflictRL : ¬ (a ∧ ¬ b)) :
    (a ∧ c) ∧ (b ∧ d) := by
  classical
  exact ⟨⟨noMissingLeft, by
      by_contra h
      exact noConflictLR ⟨h, noMissingRight⟩⟩,
    ⟨by
      by_contra h
      exact noConflictRL ⟨noMissingLeft, h⟩, noMissingRight⟩⟩

variable {X Z E : Type} [DecidableEq E]

/-- Members of one fiber are identified by their flip sets. Relative to
    any reference in the fiber all new flips lie in its shared edge set. -/
theorem fiber (S : Finset X) (flips shared : X → Finset E) (k D : ℕ)
    (size : ∀ x ∈ S, (flips x).card = k)
    (small : ∀ x ∈ S, (shared x).card ≤ D)
    (unique : ∀ x ∈ S, ∀ y ∈ S, flips x = flips y → x = y)
    (force : ∀ x ∈ S, ∀ y ∈ S, ∀ e ∈ flips x, e ∉ flips y → e ∈ shared y) :
    S.card ≤ (k + D).choose k := by
  rcases S.eq_empty_or_nonempty with h | ⟨y, hy⟩
  · simp [h]
  have fit : (flips y ∪ shared y).card ≤ k + D := by
    apply (card_union_le _ _).trans
    rw [size y hy]
    exact Nat.add_le_add_left (small y hy) _
  have sub : ∀ x ∈ S, flips x ∈ (flips y ∪ shared y).powersetCard k := by
    intro x hx
    refine mem_powersetCard.mpr ⟨?_, size x hx⟩
    intro e he
    by_cases h : e ∈ flips y
    · exact mem_union.mpr (Or.inl h)
    exact mem_union.mpr (Or.inr (force x hx y hy e he h))
  exact (card_le_card_of_injOn flips sub unique).trans (by
    rw [card_powersetCard]
    exact Nat.choose_le_choose k fit)

/-- Apply the fiber bound to actual labels (cut, matching, flipped center).
    The number of uses of a physical gate does not occur. -/
theorem charge [DecidableEq Z] (S : Finset X) (Zs : Finset Z) (tag : X → Z)
    (flips shared : X → Finset E) (k D : ℕ)
    (maps : ∀ x ∈ S, tag x ∈ Zs)
    (size : ∀ x ∈ S, (flips x).card = k)
    (small : ∀ x ∈ S, (shared x).card ≤ D)
    (unique : ∀ x ∈ S, ∀ y ∈ S, tag x = tag y → flips x = flips y → x = y)
    (force : ∀ x ∈ S, ∀ y ∈ S, tag x = tag y →
      ∀ e ∈ flips x, e ∉ flips y → e ∈ shared y) :
    S.card ≤ Zs.card * (k + D).choose k := by
  classical
  have m : S.toSet.MapsTo tag Zs := fun x hx => maps x hx
  rw [card_eq_sum_card_fiberwise m]
  calc
    _ ≤ ∑ _z ∈ Zs, (k + D).choose k := by
      apply sum_le_sum
      intro z _
      apply fiber _ flips shared k D
      · intro x hx
        exact size x (mem_filter.mp hx).1
      · intro x hx
        exact small x (mem_filter.mp hx).1
      · intro x hx y hy
        obtain ⟨hx, ex⟩ := mem_filter.mp hx
        obtain ⟨hy, ey⟩ := mem_filter.mp hy
        exact unique x hx y hy (ex.trans ey.symm)
      · intro x hx y hy
        obtain ⟨hx, ex⟩ := mem_filter.mp hx
        obtain ⟨hy, ey⟩ := mem_filter.mp hy
        exact force x hx y hy (ex.trans ey.symm)
    _ = _ := by simp

#print axioms one_extra
#print axioms both_shared
#print axioms fiber
#print axioms charge

end SharedColumns
