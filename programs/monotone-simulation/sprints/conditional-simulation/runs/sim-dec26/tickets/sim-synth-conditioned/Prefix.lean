import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Conditioned
open Finset

/-- Probability price for conditioning independent fair bits one above
    the middle, in a group of twice n slots. -/
theorem aboveMiddle (n : ℕ) (hn : 0 < n) :
    2 ^ (2*n) ≤ (2*n+1) * (2 * (2*n).choose (n+1)) := by
  have step : (2*n).choose n ≤ 2 * (2*n).choose (n+1) := by
    have h := Nat.choose_succ_right_eq (2*n) n
    rw [show 2*n-n = n by omega] at h
    apply le_of_mul_le_mul_right _ hn
    rw [← h, mul_assoc, mul_comm 2]
    exact (Nat.mul_le_mul_left _ (show n+1 ≤ n*2 by omega)).trans_eq (by ac_rfl)
  rw [← Nat.sum_range_choose]
  calc
    _ ≤ ∑ _r ∈ range (2*n+1), 2*(2*n).choose (n+1) := by
      apply sum_le_sum
      intro r _
      have h := Nat.choose_le_middle r (2*n)
      rw [show 2*n/2 = n by omega] at h
      exact h.trans step
    _ = _ := by simp

/-- A support classifier can spend one suffix identifier for an
    early receipt, or identify the entire unread suffix at the cut. -/
theorem receipts {X C : Type} [DecidableEq C] (hits : Finset X)
    (allowed : Finset C) (u D : ℕ) (receipt : X → C × ℕ)
    (marked : ∀ x ∈ hits, (receipt x).1 ∈ allowed)
    (short : ∀ x ∈ hits, (receipt x).2 < 2^(D-u))
    (decode : Set.InjOn receipt hits) :
    hits.card ≤ allowed.card * 2^(D-u) := by
  have sub : hits.image receipt ⊆ allowed ×ˢ range (2^(D-u)) := by
    intro p hp
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hp
    exact mem_product.mpr ⟨marked x hx, mem_range.mpr (short x hx)⟩
  have h := card_le_card sub
  rw [card_image_of_injOn decode, card_product, card_range] at h
  exact h

/-- Restoring the other positions in one critical data group and
    accounting for suffixes gives the per-group factor in the bound. -/
theorem restore (n d : ℕ) (hn : 0 < n) (hd : d ≤ 2*n) :
    2^(2*n-d) * 2^d ≤ (2*n+1) * (2*(2*n).choose (n+1)) := by
  rw [← pow_add, Nat.sub_add_cancel hd]
  exact aboveMiddle n hn

#print axioms aboveMiddle
#print axioms receipts
#print axioms restore
end Conditioned
