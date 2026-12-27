import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Integer form of the packet argument. Costs and slack are in bits.
One record includes the locations and the boundary data for an entire
packet of pieces. Record multiplicity within a path is avoidable by its
slab and piece names. Multiplicities of seeds are permitted.

Assumptions about the paths, rectangular replay, marginal uniformity,
the coding bound and the source circuits are external to this file.
-/

namespace TapeStream

open Finset
variable {P X Y : Type} [DecidableEq X]

def poor (bits fee options : P → ℕ) (d : ℕ) (p : P) : Prop :=
  options p * 2 ^ (fee p + d) < 2 ^ bits p

/-- Whole-packet accounting forces a deficient record.
The product hypothesis is obtained by simultaneously splicing all the packets. -/
theorem exists_poor (s : Finset P) (bits fee options : P → ℕ)
    (d L catalogue budget : ℕ)
    (cover : ∑ p ∈ s, bits p = L)
    (product : ∏ p ∈ s, options p ≤ catalogue)
    (bill : ∑ p ∈ s, (fee p + d) ≤ budget)
    (small : catalogue * 2 ^ budget < 2 ^ L) :
    ∃ p ∈ s, poor bits fee options d p := by
  by_contra h
  have ok (p : P) (hp : p ∈ s) :
      2 ^ bits p ≤ options p * 2 ^ (fee p + d) :=
    le_of_not_gt (fun h' => h ⟨p, hp, h'⟩)
  have bound := prod_le_prod (fun p (_ : p ∈ s) => Nat.zero_le (2 ^ bits p)) ok
  rw [prod_mul_distrib, prod_pow_eq_pow_sum, prod_pow_eq_pow_sum, cover] at bound
  exact (Nat.not_le_of_lt small)
    (bound.trans (Nat.mul_le_mul product (Nat.pow_le_pow_right (by decide) bill)))

/-- Charge a bad event at its dyadic code mass, scaled by a common denominator. -/
theorem local_mass (m count variants price size d depth : ℕ)
    (occurs : 0 < variants)
    (len : price ≤ depth)
    (marginal : price < size → count * 2 ^ size ≤ m * variants)
    (bad : variants * 2 ^ (price + d) < 2 ^ size) :
    count * 2 ^ d * 2 ^ depth ≤ m * 2 ^ (depth - price) := by
  have cheap : price < size := by
    by_contra h
    have le : size ≤ price + d := by omega
    have a : 2 ^ size ≤ 2 ^ (price + d) := Nat.pow_le_pow_right (by decide) le
    exact (Nat.not_le_of_lt bad) (a.trans (Nat.le_mul_of_pos_left _ occurs))
  have first : count * 2 ^ (price + d) ≤ m := by
    apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := size) (by decide : 0 < 2))
    calc
      _ = count * 2 ^ size * 2 ^ (price + d) := Nat.mul_right_comm _ _ _
      _ ≤ m * variants * 2 ^ (price + d) := Nat.mul_le_mul_right _ (marginal cheap)
      _ = m * (variants * 2 ^ (price + d)) := Nat.mul_assoc _ _ _
      _ ≤ m * 2 ^ size := Nat.mul_le_mul_left _ bad.le
  calc
    _ = count * 2 ^ (price + d) * 2 ^ (depth - price) := by
      rw [show 2 ^ depth = (2 : ℕ) ^ price * 2 ^ (depth - price) by
        rw [← pow_add, Nat.add_sub_of_le len], pow_add]
      ring
    _ ≤ _ := Nat.mul_le_mul_right _ first

/-- One fixed complete output. Every successful seed has a set of records.
Only cheap records need the unconditioned tuple bound. -/
theorem one_word [DecidableEq P] (fast : Finset X) (all : Finset P)
    (used : X → Finset P) (bits fee options : P → ℕ)
    (m d L catalogue budget depth : ℕ)
    (realized : ∀ x ∈ fast, used x ⊆ all)
    (cover : ∀ x ∈ fast, ∑ p ∈ used x, bits p = L)
    (product : ∀ x ∈ fast, ∏ p ∈ used x, options p ≤ catalogue)
    (bill : ∀ x ∈ fast, ∑ p ∈ used x, (fee p + d) ≤ budget)
    (small : catalogue * 2 ^ budget < 2 ^ L)
    (positive : ∀ p ∈ all, 0 < options p)
    (len : ∀ p ∈ all, fee p ≤ depth)
    (kraft : ∑ p ∈ all, 2 ^ (depth - fee p) ≤ (2 : ℕ) ^ depth)
    (marginal : ∀ p ∈ all, fee p < bits p →
       #{x ∈ fast | p ∈ used x} * 2 ^ bits p ≤ m * options p) :
    fast.card * 2 ^ d ≤ m := by
  classical
  let bad := all.filter (poor bits fee options d)
  let event := fun p => fast.filter (fun x => p ∈ used x)
  have sub : fast ⊆ bad.biUnion event := by
    intro x hx
    obtain ⟨p, hp, h⟩ := exists_poor (used x) bits fee options d L catalogue budget
      (cover x hx) (product x hx) (bill x hx) small
    exact mem_biUnion.mpr ⟨p, mem_filter.mpr ⟨realized x hx hp, h⟩,
      mem_filter.mpr ⟨hx, hp⟩⟩
  have cost (p : P) (hp : p ∈ bad) :
      (event p).card * 2 ^ d * 2 ^ depth ≤ m * 2 ^ (depth - fee p) := by
    obtain ⟨ha,hb⟩ := mem_filter.mp hp
    exact local_mass m (event p).card (options p) (fee p) (bits p) d depth
      (positive p ha) (len p ha) (marginal p ha) hb
  have weight : ∑ p ∈ bad, 2 ^ (depth - fee p) ≤ (2 : ℕ) ^ depth :=
    le_trans (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)) kraft
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := depth) (by decide : 0 < 2))
  calc
    _ ≤ (∑ p ∈ bad, (event p).card) * 2 ^ d * 2 ^ depth :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ ((card_le_card sub).trans card_biUnion_le))
    _ = ∑ p ∈ bad, (event p).card * 2 ^ d * 2 ^ depth := by rw [sum_mul, sum_mul]
    _ ≤ ∑ p ∈ bad, m * 2 ^ (depth - fee p) := sum_le_sum cost
    _ ≤ m * 2 ^ depth := by rw [← mul_sum]; exact Nat.mul_le_mul_left _ weight

/-- Union over complete output words. Each monitor may use a different
record alphabet and code. No joint distributional independence is needed. -/
theorem outputs (fast : Finset X) (labels : Finset Y)
    (event : Y → Finset X) (m d : ℕ)
    (cover : fast ⊆ labels.biUnion event)
    (tail : ∀ y ∈ labels, (event y).card * 2 ^ d ≤ m) :
    fast.card * 2 ^ d ≤ labels.card * m := by
  calc
    _ ≤ (∑ y ∈ labels, (event y).card) * 2 ^ d :=
      Nat.mul_le_mul_right _ ((card_le_card cover).trans card_biUnion_le)
    _ = ∑ y ∈ labels, (event y).card * 2 ^ d := sum_mul _ _ _
    _ ≤ ∑ _y ∈ labels, m := sum_le_sum tail
    _ = _ := by simp

#print axioms exists_poor
#print axioms local_mass
#print axioms one_word
#print axioms outputs
end TapeStream
