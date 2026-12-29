import Mathlib.Data.Finset.Card

namespace ComponentCensus

open Finset

variable {α : Type} [DecidableEq α]

/-- Membership in a union of classes, tested with the cardinality of
the union rounded down, can be complemented at any large class. -/
theorem complement (T R : Finset α) (a : α) (b : ℕ) (hb : 0 < b)
    (large : b ≤ R.card)
    (yes : a ∈ T → R ⊆ T) (no : a ∉ T → Disjoint T R) :
    (T.card / b + 1) * b ≤ (T ∪ R).card ↔ a ∉ T := by
  constructor
  · intro h ha
    rw [union_eq_left.mpr (yes ha)] at h
    have bad := (Nat.le_div_iff_mul_le hb).mpr h
    omega
  · intro ha
    rw [card_union_of_disjoint (no ha), Nat.add_mul, Nat.one_mul]
    exact Nat.add_le_add (Nat.div_mul_le_self _ _) large

/-- In a sum of unary counters the missing bit is recoverable by omission.
This is the only external index used by the census. -/
theorem omission (U : Finset α) (a : α) :
    U.card ≤ (U.erase a).card ↔ a ∉ U := by
  constructor
  · intro h ha
    have := card_erase_lt_of_mem ha
    omega
  · intro ha
    apply card_le_card
    intro u hu
    exact mem_erase.mpr ⟨fun eq => ha (eq ▸ hu), hu⟩

#print axioms complement
#print axioms omission

end ComponentCensus
