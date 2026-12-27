import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Summing squared count contractions with a randomly selected block collection.
The weight p excludes collections of excessive total length. -/
namespace LiftMean.Blocks
open Finset

variable {I J : Type} [Fintype I] [Fintype J]

/-- The bound for a fixed S when selected collections have small
expected extra length. No independence is required in this step. -/
theorem trim (q cost : J → ℝ) (keep : J → Prop) [DecidablePred keep]
    (hq : ∀ j, 0 ≤ q j) (hc : ∀ j, 0 ≤ cost j)
    {b : ℝ} (hb : 0 < b) (reject : ∀ j, ¬ keep j → b ≤ cost j)
    (hm : 2 * ∑ j, q j * cost j ≤ b * ∑ j, q j) :
    ∑ j, q j ≤ 2 * ∑ j, if keep j then q j else 0 := by
  have h : b * (∑ j, q j) ≤ b * (∑ j, if keep j then q j else 0) +
      ∑ j, q j * cost j := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun j _ => ?_
    by_cases hj : keep j
    · rw [if_pos hj]
      exact le_add_of_nonneg_right (mul_nonneg (hq j) (hc j))
    · rw [if_neg hj, mul_zero, zero_add, mul_comm]
      exact mul_le_mul_of_nonneg_left (reject j hj) (hq j)
  apply le_of_mul_le_mul_left _ hb
  linarith

/-- Each i represents a block support and j a sampled collection.
On small supports the contraction is paid by inclusion, on large ones by tail.
The sum of energies within any allowed collection is at most C. -/
theorem aggregate (E rate : I → ℝ) (p : J → ℝ)
    (inside : I → J → Prop) [∀ i j, Decidable (inside i j)]
    (hE : ∀ i, 0 ≤ E i) (hp : ∀ j, 0 ≤ p j) (mass : ∑ j, p j ≤ 1)
    {C tail total : ℝ} (hC : 0 ≤ C) (ht : 0 ≤ tail)
    (localCap : ∀ j, ∑ i, (if inside i j then E i else 0) ≤ C)
    (globalCap : ∑ i, E i ≤ total)
    (h : ∀ i, rate i ≤ 2 * (∑ j, if inside i j then p j else 0) ∨ rate i ≤ tail) :
    ∑ i, E i * rate i ≤ 2 * C + tail * total := by
  have one (i : I) : E i * rate i ≤
      2 * (∑ j, p j * (if inside i j then E i else 0)) + tail * E i := by
    have hi : 0 ≤ ∑ j, if inside i j then p j else 0 :=
      sum_nonneg fun j _ => by split; exact hp j; exact le_rfl
    have hrate : rate i ≤ 2 * (∑ j, if inside i j then p j else 0) + tail := by
      rcases h i with h | h
      · exact h.trans (le_add_of_nonneg_right ht)
      · exact h.trans (le_add_of_nonneg_left (mul_nonneg (by norm_num) hi))
    have heq : ∑ j, p j * (if inside i j then E i else 0) =
        (∑ j, if inside i j then p j else 0) * E i := by
      rw [sum_mul]
      refine sum_congr rfl fun j _ => ?_
      by_cases hij : inside i j <;> simp [hij]
    rw [heq, mul_comm, ← mul_assoc, ← add_mul]
    exact mul_le_mul_of_nonneg_right hrate (hE i)
  refine (sum_le_sum (s := univ) (fun i _ => one i)).trans ?_
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_comm]
  refine add_le_add (mul_le_mul_of_nonneg_left ?_ (by norm_num)) ?_
  · calc
      _ ≤ ∑ j, p j * C := by
        refine sum_le_sum fun j _ => ?_
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (localCap j) (hp j)
      _ ≤ C := by
        rw [← sum_mul]
        exact mul_le_of_le_one_left hC mass
  · exact mul_le_mul_of_nonneg_left globalCap ht

end LiftMean.Blocks
#print axioms LiftMean.Blocks.trim
#print axioms LiftMean.Blocks.aggregate
