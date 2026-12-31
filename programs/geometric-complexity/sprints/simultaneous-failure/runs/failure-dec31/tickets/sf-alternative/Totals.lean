import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/-! Checks for the prefix discrepancy test. Thresholds and insertion
ranks are natural numbers. One selector and one control are fixed. -/
namespace OrderTotals
open Finset

def cross (r s k l : ℕ) (after : Bool) : ℕ :=
  let x := decide (r < l)
  let y := if after then decide (k ≤ l) else decide (k < l)
  if k ≤ s then (if x && !y then 1 else 0)
  else (if !x && y then 1 else 0)

theorem tight (s k l : ℕ) (b : Bool) :
    cross s s k l b = 0 := by
  cases b <;> simp [cross] <;> split_ifs <;> omega

theorem right_mismatch (r s k l : ℕ) (h' : k ≤ s) :
    cross r s k l false = 1 ↔ r < l ∧ l ≤ k := by
  simp [cross, h']

theorem left_mismatch (r s k l : ℕ) (h : s < k) :
    cross r s k l true = 1 ↔ k ≤ l ∧ l ≤ r := by
  simp [cross, Nat.not_le.mpr h, and_comm]

theorem right_count (r k : ℕ) :
    (Ioc r k).card = k-r := by simp

theorem left_count (r k : ℕ) :
    (Icc k r).card = r+1-k := by simp

/-- Even the adversarially retained distinct positive distances
sum to at least the triangle of their cardinality. -/
theorem triangle (S : Finset ℕ) (hp : ∀ a ∈ S, 0 < a) :
    S.card * (S.card+1) ≤ 2 * ∑ a ∈ S, a := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases h : S.Nonempty
    · let k := S.max' h
      have hk : k ∈ S := S.max'_mem h
      have sub : S ⊆ Icc 1 k := fun a ha =>
        mem_Icc.mpr ⟨hp a ha, le_max' S a ha⟩
      have size : S.card ≤ k := by simpa using card_le_card sub
      have rec := ih (S.erase k) (erase_ssubset hk)
        (fun a ha => hp a (mem_of_mem_erase ha))
      let n := (S.erase k).card
      have hn : n + 1 = S.card := card_erase_add_one hk
      have hsum : (∑ a ∈ S.erase k, a) + k = ∑ a ∈ S, a :=
        sum_erase_add _ _ hk
      calc
        _ = n * (n+1) + 2 * S.card := by rw [← hn]; ring
        _ ≤ 2 * (∑ a ∈ S.erase k, a) + 2*k :=
          Nat.add_le_add rec (Nat.mul_le_mul_left 2 size)
        _ = _ := by rw [← Nat.mul_add, hsum]
    · simp [not_nonempty_iff_eq_empty.mp h]

#print axioms tight
#print axioms right_mismatch
#print axioms left_mismatch
#print axioms right_count
#print axioms left_count
#print axioms triangle
end OrderTotals
