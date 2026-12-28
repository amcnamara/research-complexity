import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Ring

namespace ClockShell
open Finset

-- A computable enclosure controls absolute error even for arbitrary values.
theorem clip (lo hi truth x : ℤ) (low : lo ≤ truth) (high : truth ≤ hi) :
    let y := max lo (min hi x)
    |y - truth| ≤ |x - truth| ∧ |y - truth| ≤ hi - lo := by
  dsimp
  rw [abs_le, abs_le]
  have a := le_abs_self (x - truth)
  have b := neg_le_abs (x - truth)
  omega

-- r = Q*a+u. Store u in a field whose width determines Q. The length
-- carries the quotient a for all Q choices of t.
theorem recover (Q a t u : ℕ) (ht : t < Q) :
    Q * ((4*(Q*a)+t)/(4*Q)) + u = Q*a+u := by
  have h : 0 < 4*Q := by omega
  rw [show 4*(Q*a)+t = t+(4*Q)*a by ring, Nat.add_mul_div_left _ _ h,
      Nat.div_eq_of_lt (show t < 4*Q by omega), zero_add]

theorem copiesFit (N Q base u t M : ℕ) (lo : N ≤ base)
    (top : base+Q ≤ 2*N) (hu : u < Q) (ht : t < Q)
    (small : 2*Q ≤ N) (count : M ≤ N) :
    4*N ≤ 4*base+t ∧ 4*base+t < 8*N ∧
      2*(base+u)+M ≤ 4*base+t := by
  omega

theorem majority (calls good bad : Finset ℕ) (cover : calls ⊆ good ∪ bad)
    (few : 2*bad.card < calls.card) : bad.card < good.card := by
  have all := (card_le_card cover).trans (card_union_le good bad)
  omega

-- Each slot in one table and one dyadic length shell can be assigned to
-- just one label. Count labels with enough copies to resist total erasure.
theorem heavyLabels (labels slots : Finset ℕ) (copies : ℕ → Finset ℕ)
    (budget : ℕ) (inside : ∀ i ∈ labels, copies i ⊆ slots)
    (unique : (labels : Set ℕ).PairwiseDisjoint copies)
    (heavy : ∀ i ∈ labels, budget < (copies i).card) :
    labels.card * (budget+1) ≤ slots.card := by
  have subset : labels.biUnion copies ⊆ slots := by
    intro x hx
    obtain ⟨i, hi, hx⟩ := mem_biUnion.mp hx
    exact inside i hi hx
  calc
    _ = ∑ _i ∈ labels, (budget+1) := (sum_const_nat (fun _ _ => rfl)).symm
    _ ≤ ∑ i ∈ labels, (copies i).card :=
      sum_le_sum (fun i hi => Nat.succ_le_of_lt (heavy i hi))
    _ = (labels.biUnion copies).card := (card_biUnion unique).symm
    _ ≤ _ := card_le_card subset

#print axioms clip
#print axioms recover
#print axioms copiesFit
#print axioms majority
#print axioms heavyLabels
end ClockShell
