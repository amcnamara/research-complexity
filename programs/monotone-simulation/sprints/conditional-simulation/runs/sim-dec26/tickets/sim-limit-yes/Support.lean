import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace YesSupport
open Finset

/-- At least half of all types are absent. The per-type target is t
after scaling by the mass of comparator negatives. -/
theorem missing (all used : Finset ℕ) (a : ℕ → ℝ) (t : ℝ)
    (zero : ∀ i ∈ all, i ∉ used → a i = 0)
    (sparse : 2*used.card ≤ all.card)
    (heavy : 1/2 ≤ (all.card : ℝ)*t) (nt : 0 ≤ t) :
    1/4 ≤ ∑ i ∈ all, |a i-t| := by
  have size : all.card ≤ 2*(all \ used).card := by
    have h := le_card_sdiff used all
    omega
  have realSize : (all.card : ℝ) ≤ 2*((all \ used).card : ℝ) := by
    exact_mod_cast size
  have absent : (∑ i ∈ all \ used, |a i-t|) = ((all \ used).card : ℝ)*t := by
    calc
      _ = ∑ _ ∈ all \ used, t := by
        apply sum_congr rfl
        intro i hi
        obtain ⟨ha, hu⟩ := mem_sdiff.mp hi
        rw [zero i ha hu, zero_sub, abs_neg, abs_of_nonneg nt]
      _ = _ := by simp
  have sub : (∑ i ∈ all \ used, |a i-t|) ≤ ∑ i ∈ all, |a i-t| :=
    sum_le_sum_of_subset_of_nonneg sdiff_subset (fun _ _ _ => abs_nonneg _)
  rw [absent] at sub
  linarith only [sub, heavy, mul_le_mul_of_nonneg_right realSize nt]

/-- Aggregate row lower bounds over groups with the same size k.
Here r denotes the square root of k and c is the sign constant. -/
theorem aggregate (groups : Finset ℕ) (mass signal : ℕ → ℝ) (r c : ℝ)
    (hc : 0 ≤ c) (total : 1/4 ≤ ∑ g ∈ groups, mass g)
    (rows : ∀ g ∈ groups, c*mass g ≤ r*signal g) :
    c/4 ≤ r * ∑ g ∈ groups, signal g := by
  have h := sum_le_sum rows
  rw [← mul_sum, ← mul_sum] at h
  linarith only [mul_le_mul_of_nonneg_left total hc, h]

#print axioms missing
#print axioms aggregate
end YesSupport
