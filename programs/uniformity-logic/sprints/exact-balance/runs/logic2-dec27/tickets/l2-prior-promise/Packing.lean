import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

namespace DirectSlots
open Finset

/- Every slot addresses one target (possibly outside the band).
   Avoid all short slots before counting the remaining copies. -/
theorem thin {ι α : Type*} [DecidableEq α]
    (band : Finset α) (short long : Finset ι) (addr : ι → α)
    (m cap : ℕ) (pos : 0 < m)
    (room : short.card + m ≤ band.card) (budget : long.card ≤ m * cap) :
    ∃ r ∈ band, (∀ s ∈ short, addr s ≠ r) ∧
      (long.filter (fun s => addr s = r)).card ≤ cap := by
  let A := band \ short.image addr
  have many : m ≤ A.card := by
    have h := le_card_sdiff (short.image addr) band
    have hi : (short.image addr).card ≤ short.card := card_image_le
    unfold A
    omega
  have nonempty : A.Nonempty := card_pos.mp (pos.trans_le many)
  have low : ∃ r ∈ A, (long.filter (fun s => addr s = r)).card ≤ cap := by
    by_contra h
    have bigger (r : α) (hr : r ∈ A) :
        cap < (long.filter (fun s => addr s = r)).card :=
      Nat.lt_of_not_le (fun small => h ⟨r, hr, small⟩)
    have sums := sum_lt_sum_of_nonempty nonempty bigger
    rw [sum_const, Nat.nsmul_eq_mul, sum_card_fiberwise_eq_card_filter] at sums
    have bound : (long.filter (fun s => addr s ∈ A)).card ≤ A.card * cap :=
      (card_filter_le _ _).trans (budget.trans (Nat.mul_le_mul_right _ many))
    exact (Nat.not_lt.mpr bound) sums
  obtain ⟨r, hr, size⟩ := low
  obtain ⟨inside, avoid⟩ := mem_sdiff.mp hr
  exact ⟨r, inside, fun s hs eq => avoid (mem_image.mpr ⟨s, hs, eq⟩), size⟩

#print axioms thin
end DirectSlots
