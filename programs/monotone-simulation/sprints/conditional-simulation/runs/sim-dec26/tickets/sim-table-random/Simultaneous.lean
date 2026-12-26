import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RandomMask
open Finset

/-- Cancel g of the h erasure powers against the cost of simultaneous
    block sets. The count bound is multiplied through by the rate. -/
theorem cancel (g t : ℕ) (c k b e : ℝ)
    (hk : 0 ≤ k) (hb : 0 ≤ b)
    (num : c*b^g ≤ e^g) (price : (2*e*k)^g*(k*b)^t ≤ 1) :
    2^g * (c * (k*b)^(g+t)) ≤ (1:ℝ) := by
  rw [pow_add]
  calc
    _ = (2*k)^g * (k*b)^t * (c*b^g) := by simp only [mul_pow]; ring
    _ ≤ (2*k)^g * (k*b)^t * e^g := by
      apply mul_le_mul_of_nonneg_left num
      exact mul_nonneg (pow_nonneg (mul_nonneg (by norm_num) hk) _)
        (pow_nonneg (mul_nonneg hk hb) _)
    _ = (2*e*k)^g*(k*b)^t := by simp only [mul_pow]; ring
    _ ≤ _ := price

/-- One fixed sample suffices across all requirements. The two uses
    have different events: missing every partition for a word, or
    missing every copy for a word and a specified erasure. -/
theorem fixSample {X A : Type} [DecidableEq A] (words : Finset X)
    (draws : Finset A) (fail : X → Finset A) (n : ℕ)
    (cap : ∀ x ∈ words, (fail x).card ≤ n)
    (small : words.card*n < draws.card) :
    ∃ a ∈ draws, ∀ x ∈ words, a ∉ fail x := by
  have bound : (words.biUnion fail).card ≤ words.card*n := by
    apply card_biUnion_le.trans
    apply (sum_le_sum cap).trans
    simp
  obtain ⟨a, ha, ok⟩ := exists_mem_not_mem_of_card_lt_card (bound.trans_lt small)
  exact ⟨a, ha, fun x hx hf => ok (mem_biUnion.mpr ⟨x,hx,hf⟩)⟩

/-- One failing label erasure rejects each feasible false label,
    while at a successful low label every erasure must work. -/
theorem labels {L E : Type} (feasible : L → Prop) (gate : L → E → Prop)
    (target : Prop)
    (low : target → ∃ i, feasible i ∧ ∀ j, gate i j)
    (high : ¬target → ∀ i, feasible i → ∃ j, ¬gate i j) :
    (∃ i, feasible i ∧ ∀ j, gate i j) ↔ target := by
  refine ⟨?_, low⟩
  rintro ⟨i, hi, hall⟩
  by_contra h
  obtain ⟨j, miss⟩ := high h i hi
  exact miss (hall j)

#print axioms cancel
#print axioms fixSample
#print axioms labels
end RandomMask
