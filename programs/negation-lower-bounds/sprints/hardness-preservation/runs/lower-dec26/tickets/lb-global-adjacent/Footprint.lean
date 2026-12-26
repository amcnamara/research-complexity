import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Footprint
open Finset

/-- Intersecting a forbidden coordinate with a candidate edge from a
    free vertex can be avoided in both directions of the exchange. -/
theorem spare {V : Type} [DecidableEq V]
    (free avoid near bad : Finset V) (first second : V → Finset V)
    (D t : ℕ) (hNear : near.card ≤ D) (hBad : bad.card ≤ t)
    (hFirst : ∀ i ∈ near, (first i).card ≤ t)
    (hSecond : ∀ i ∈ bad, (second i).card ≤ D)
    (many : avoid.card + D*t + t*D < free.card) :
    ∃ j ∈ free, j ∉ avoid ∧ (∀ i ∈ near, j ∉ first i) ∧
      (∀ i ∈ bad, j ∉ second i) := by
  have f : (near.biUnion first).card ≤ D*t :=
    (card_biUnion_le_card_mul near first t hFirst).trans (Nat.mul_le_mul_right t hNear)
  have s : (bad.biUnion second).card ≤ t*D :=
    (card_biUnion_le_card_mul bad second D hSecond).trans (Nat.mul_le_mul_right D hBad)
  let forbidden := avoid ∪ near.biUnion first ∪ bad.biUnion second
  have small : forbidden.card < free.card := by
    have firstbound := card_union_le avoid (near.biUnion first)
    have total := card_union_le (avoid ∪ near.biUnion first) (bad.biUnion second)
    dsimp [forbidden]
    omega
  obtain ⟨j,hj,hj'⟩ := exists_mem_not_mem_of_card_lt_card small
  simp only [forbidden, mem_union, mem_biUnion, not_or, not_exists, not_and] at hj'
  exact ⟨j,hj,hj'.1.1,hj'.1.2,hj'.2⟩

/-- Taking the difference of two even triples modulo two yields an
    even translation on the three port pairs. -/
theorem even_change (a b c a' b' c' : ℕ)
    (h : (a+b+c)%2=0) (h' : (a'+b'+c')%2=0) :
    ((a+a')+(b+b')+(c+c'))%2=0 := by omega

/-- Each newly pinned pair accounts for at most one high promotion.
    The uncovered branches grow linearly in the number of leaves. -/
theorem branches (allBranches used pins leaves : ℕ) (h : used ≤ pins)
    (h' : 2*pins ≤ allBranches) :
    allBranches*leaves ≤ 2*((allBranches-used)*leaves) := by
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ (by omega)

#print axioms spare
#print axioms even_change
#print axioms branches
end Footprint
