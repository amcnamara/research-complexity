import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Supply.Direct
open Finset

/-- Even if high groups contain more than their minimum, the mandatory
    dummy and group floors bound the number of high groups. -/
theorem upper {ι : Type} [DecidableEq ι] (groups : Finset ι) (ones : ι → ℕ)
    (d outside dummy a gap w : ℕ)
    (balance : outside + groups.card*d + groups.card = w)
    (weight : outside + (∑ i ∈ groups, ones i) + dummy ≤ w + gap)
    (floorDummies : groups.card ≤ dummy + a)
    (floorData : ∀ i ∈ groups, d ≤ ones i) :
    (groups.filter fun i => d < ones i).card ≤ a + gap := by
  have lo : ∑ i ∈ groups, (d + if d < ones i then 1 else 0) ≤
      ∑ i ∈ groups, ones i := by
    refine sum_le_sum fun i hi => ?_
    have h := floorData i hi
    split <;> omega
  rw [sum_add_distrib, sum_const, Nat.nsmul_eq_mul, ← sum_filter, sum_const,
      Nat.nsmul_eq_mul, mul_one] at lo
  omega

/-- When a zero is lost the low sign is absent, even though the
    positive degree continues to distinguish a high. -/
theorem low (d hits : ℕ) (hd : 0 < d) :
    (d ≤ d - hits ↔ hits = 0) ∧ ¬(d ≤ d - 1 - hits) := by omega

/-- Every successive conditional probability of marking a high
    cell is at least one third provided the stated slack holds. -/
theorem fraction (high total g i : ℕ) (slack : total + 2*g ≤ 3*high)
    (step : i < g) : total - i ≤ 3*(high-i) := by omega

/-- Several marks at one high group do not affect threshold decoding. -/
theorem fillHigh (d a h z gap : ℕ) (above : h ≤ z)
    (range : z ≤ h + gap) (enough : gap ≤ a) :
    h + gap - z ≤ a ∧
    (z - h) + (h + gap - z) = gap ∧
    d < d + 1 + (h + gap - z) := by omega

#print axioms upper
#print axioms low
#print axioms fraction
#print axioms fillHigh
end Supply.Direct
