import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

namespace GreedyAudit
open Finset

variable {α : Type} [DecidableEq α]

/-- A wrong answer class F to the failed prediction is no larger than
the class P voting for that prediction at the start of this round. -/
theorem minority (C P F : Finset α) (hP : P ⊆ C) (hF : F ⊆ C)
    (disj : Disjoint P F) (modal : F.card ≤ P.card) :
    2*F.card ≤ C.card := by
  have h := card_le_card (union_subset hP hF)
  rw [card_union_of_disjoint disj] at h
  omega

/-- Follow the branch on which the fixed predictions continue to
match. At each step compare the dropped set to the still pending test
that will actually fail. Its error set contains the final survivors. -/
theorem residual (live err : ℕ → Finset α) (last F : Finset α) (k : ℕ)
    (update : ∀ i < k, live (i+1) = live i \ err i)
    (keep : ∀ i < k, F ⊆ live i)
    (wrong : F ⊆ last)
    (greedy : ∀ i < k, (live i ∩ last).card ≤ (live i ∩ err i).card) :
    k*F.card ≤ (live 0).card := by
  have inv (i : ℕ) (hi : i ≤ k) : (live i).card + i*F.card ≤ (live 0).card := by
    induction i with
    | zero => simp
    | succ i ih =>
      have lt : i < k := hi
      have drops := (card_le_card (subset_inter (keep i lt) wrong)).trans (greedy i lt)
      have count := card_sdiff_add_card_inter (live i) (err i)
      have h := ih (Nat.le_of_lt lt)
      rw [update i lt, Nat.succ_mul]
      omega
  exact (Nat.le_add_left _ _).trans (inv k le_rfl)

/-- Squaring pays for odd probe counts exactly, without rounding
an information gain separately at each restart. -/
theorem four (k F C : ℕ) (size : k ≤ 4) (half : 2*F ≤ C)
    (rank : k*F ≤ C) : 2^k*F^2 ≤ C^2 := by
  have ar : 2^k ≤ (max 2 k)^2 := by
    have h : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 := by omega
    rcases h with h|h|h|h|h <;> subst k <;> decide
  have m : max 2 k * F ≤ C := by
    rcases le_total k 2 with h|h
    · rwa [max_eq_left h]
    · rwa [max_eq_right h]
  calc
    _ ≤ (max 2 k)^2*F^2 := Nat.mul_le_mul_right _ ar
    _ = (max 2 k * F)^2 := by ring
    _ ≤ C^2 := Nat.pow_le_pow_left m _

theorem total (rounds B : ℕ) (n q : ℕ → ℕ)
    (initial : n 0 ≤ 2^B) (zero : q 0 = 0)
    (cost : ∀ i < rounds, ∃ k, q (i+1) = q i + k ∧ 2^k*(n (i+1))^2 ≤ (n i)^2)
    (survives : 0 < n rounds) : q rounds ≤ 2*B := by
  have inv (i : ℕ) (h : i ≤ rounds) : 2^(q i)*(n i)^2 ≤ 2^(2*B) := by
    induction i with
    | zero =>
      rw [zero, pow_zero, one_mul, Nat.mul_comm 2 B, pow_mul]
      exact Nat.pow_le_pow_left initial 2
    | succ i ih =>
      obtain ⟨k, eq, step⟩ := cost i h
      rw [eq, pow_add, Nat.mul_assoc]
      exact (Nat.mul_le_mul_left _ step).trans (ih (by omega))
  have pos : 1 ≤ (n rounds)^2 := Nat.one_le_pow _ _ survives
  have a := Nat.mul_le_mul_left (2^(q rounds)) pos
  rw [Nat.mul_one] at a
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (a.trans (inv rounds le_rfl))

#print axioms minority
#print axioms residual
#print axioms four
#print axioms total
end GreedyAudit
