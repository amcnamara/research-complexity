import Mathlib.Data.Finset.Card
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Hour08Restart
open Finset

/-- Distinct candidates have separate indices, even if their tables coincide.
At each agreement, the greedy test drops at least as many indices as would
disagree with the still pending test. F survives to disagree with that test. -/
theorem before_miss {α : Type} [DecidableEq α]
    (live err : ℕ → Finset α) (pending F : Finset α) (j : ℕ)
    (update : ∀ i < j, live (i+1) = live i \ err i)
    (keep : ∀ i < j, F ⊆ live i) (wrong : F ⊆ pending)
    (order : ∀ i < j, (live i ∩ pending).card ≤ (live i ∩ err i).card) :
    (live j).card + j * F.card ≤ (live 0).card := by
  have inv (i : ℕ) (hi : i ≤ j) : (live i).card + i * F.card ≤ (live 0).card := by
    induction i with
    | zero => simp
    | succ i ih =>
      have lt : i < j := hi
      have drops := (card_le_card (subset_inter (keep i lt) wrong)).trans (order i lt)
      have count := card_sdiff_add_card_inter (live i) (err i)
      have prev := ih (Nat.le_of_lt lt)
      rw [update i lt, Nat.succ_mul]
      omega
  exact inv j le_rfl

/-- A mismatch after j agreements, given no restart after those agreements. -/
theorem restart (j C L F : ℕ) (limit : j ≤ 3)
    (greedy : L + j*F ≤ C) (minority : 2*F ≤ C)
    (continued : j = 0 ∨ 1377^j*C < 2000^j*L) :
    2000^(j+1)*F ≤ 1377^(j+1)*C := by
  have cases : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := by omega
  rcases cases with e|e|e|e <;> subst j <;>
    norm_num at greedy continued ⊢ <;> omega

/-- Exact conversion of the rational retention fraction to the bit budget. -/
theorem bits (k C F : ℕ) (shrink : 2000^k * F ≤ 1377^k * C) :
    2^(7*k) * F^13 ≤ C^13 := by
  have price : (2:ℕ)^7 * 1377^13 ≤ 2000^13 := by decide
  have a := Nat.pow_le_pow_left shrink 13
  rw [mul_pow, mul_pow] at a
  have b := Nat.pow_le_pow_left price k
  rw [mul_pow, ← pow_mul 1377, Nat.mul_comm 13 k, pow_mul 1377, ← pow_mul 2000,
      Nat.mul_comm 13 k, pow_mul 2000] at b
  apply Nat.le_of_mul_le_mul_left _ (show 0 < (2000^k)^13 by exact Nat.pow_pos (Nat.pow_pos (by decide)))
  calc
    _ = (2^7)^k * ((2000^k)^13 * F^13) := by rw [pow_mul]; ring
    _ ≤ (2^7)^k * ((1377^k)^13 * C^13) := Nat.mul_le_mul_left _ a
    _ ≤ (2000^k)^13 * C^13 := by rw [← mul_assoc]; exact Nat.mul_le_mul_right _ b

theorem accumulate (p k A C F : ℕ)
    (earlier : 2^(7*p) * C^13 ≤ A^13)
    (step : 2^(7*k) * F^13 ≤ C^13) :
    2^(7*(p+k)) * F^13 ≤ A^13 := by
  rw [Nat.mul_add, pow_add, mul_assoc]
  exact (Nat.mul_le_mul_left _ step).trans earlier

theorem cap (p B A F : ℕ) (start : A ≤ 2^B) (nonempty : 1 ≤ F)
    (paid : 2^(7*p) * F^13 ≤ A^13) : 7*p ≤ 13*B := by
  have last : 1 ≤ F^13 := Nat.one_le_pow 13 F nonempty
  have h : (2:ℕ)^(7*p) ≤ 2^(13*B) := by
    rw [Nat.mul_comm 13 B, pow_mul 2 B 13]
    exact (Nat.le_mul_of_pos_right _ last).trans (paid.trans (Nat.pow_le_pow_left start 13))
  exact (pow_le_pow_iff_right₀ (by decide : (1:ℕ) < 2)).mp h

#print axioms before_miss
#print axioms restart
#print axioms bits
#print axioms accumulate
#print axioms cap
end Hour08Restart
