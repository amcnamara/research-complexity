import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.BigOperators
import Mathlib.Tactic.Linarith

namespace SwitchHeight
open Finset

variable {ι : Type*} [DecidableEq ι]

-- On a fixed sign law, best S is the mean of the longest paths to S,
-- measured separately at each parameter word. Events score one changed edge.
theorem mean_increment {S : Finset ι} {sample : Type*} (Y : Finset sample)
    (r : Finset ι → sample → ℚ) (e : sample → ℚ) (i : ι)
    (edge : ∀ y ∈ Y, r (S.erase i) y + e y ≤ r S y) :
    (∑ y ∈ Y, r (S.erase i) y) + ∑ y ∈ Y, e y ≤ ∑ y ∈ Y, r S y := by
  rw [← sum_add_distrib]
  exact sum_le_sum edge

-- Successful detections on each moving positive law, normalized to mass 1.
-- The transfer bound includes the loss for both cosets.
theorem chain_lower (best : Finset ι → ℚ) (moving : Finset ι → ι → ℚ)
    (target : ℕ → ℚ) (loss : ℚ)
    (zero : 0 ≤ best ∅)
    (star : ∀ S, (S.card : ℚ) * target S.card ≤ ∑ i ∈ S, moving S i)
    (step : ∀ S i, i ∈ S → best (S.erase i) + moving S i ≤ best S + loss)
    (S : Finset ι) :
    (∑ j ∈ range S.card, (target (j + 1) - loss)) ≤ best S := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases hs : S = ∅
    · simpa [hs] using zero
    have ne := Finset.nonempty_iff_ne_empty.mpr hs
    have ht := card_pos.mpr ne
    have hp : 0 < (S.card : ℚ) := Nat.cast_pos.mpr ht
    let w := ∑ j ∈ range (S.card - 1), (target (j + 1) - loss)
    have lower : (S.card : ℚ) * w + (∑ i ∈ S, moving S i) ≤
        (S.card : ℚ) * (best S + loss) := by
      have aux : (∑ i ∈ S, (w + moving S i)) ≤ ∑ _i ∈ S, (best S + loss) := by
        apply sum_le_sum
        intro i hi
        have prev := ih (S.erase i) (erase_ssubset hi)
        rw [card_erase_of_mem hi] at prev
        exact (add_le_add_right prev _).trans (step S i hi)
      simpa [sum_add_distrib, sum_const, nsmul_eq_mul] using aux
    have key : (S.card : ℚ) * (w + target S.card - loss) ≤ (S.card : ℚ) * best S := by
      linarith only [lower, star S]
    have h := (mul_le_mul_left hp).mp key
    have ar : S.card - 1 + 1 = S.card := by omega
    have hx := sum_range_succ (fun j => target (j + 1) - loss) (S.card - 1)
    rw [ar] at hx
    rw [hx]
    change w + (target S.card - loss) ≤ _
    linarith only [h]

-- At a common rank section the left embedding forces a high rank and
-- the right a low one. A short proposed range makes the middle cut exact.
theorem middle_cut (n w : ℕ) (width : w < 2 * n)
    {X : Type*} (A B : X → Prop) (rank : X → ℕ)
    (lower : ∀ x, A x → n ≤ rank x)
    (upper : ∀ x, B x → rank x + n ≤ w) :
    (∀ x, A x → n ≤ rank x) ∧ (∀ x, B x → ¬n ≤ rank x) := by
  refine ⟨lower, ?_⟩
  intro x hx
  have h := upper x hx
  omega

#print axioms mean_increment
#print axioms chain_lower
#print axioms middle_cut

end SwitchHeight
