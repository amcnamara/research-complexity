import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LatePlanningCheck
open Finset

/-- The lower endpoint witnesses can be grafted just as the upper
ones. A full layer can therefore be charged against the root interval. -/
theorem frontier {α : Type} (s : Finset α) (lo hi new : α → ℝ)
    (l u δ : ℝ) (hδ : 0 ≤ δ)
    (graftLo : l ≤ ∑ i ∈ s, lo i) (graftHi : ∑ i ∈ s, hi i ≤ u)
    (cost : ∀ i ∈ s, hi i - new i ≤ δ * (hi i - lo i)) :
    (∑ i ∈ s, hi i) - (∑ i ∈ s, new i) ≤ δ * (u - l) := by
  have h := sum_le_sum cost
  rw [sum_sub_distrib, ← mul_sum, sum_sub_distrib] at h
  exact h.trans (mul_le_mul_of_nonneg_left (sub_le_sub graftHi graftLo) hδ)

/-- Accumulate one frontier loss per level. -/
theorem telescope (n : ℕ) (h : ℕ → ℝ) (k : ℝ)
    (loss : ∀ i < n, h i - h (i+1) ≤ k) :
    h 0 - h n ≤ (n : ℝ) * k := by
  have t := sum_le_sum (s := range n) (fun i hi => loss i (mem_range.mp hi))
  rw [sum_range_sub', sum_const, card_range, nsmul_eq_mul] at t
  exact t

/-- The two success events force disjoint first action distributions. -/
theorem wager (p e g : ℝ) (he : 0 < e) (hg : 3 * e ≤ g)
    (hp : p ≤ 1) (h : (1-p)*g ≤ e) : 2/3 ≤ p := by
  by_contra! hl
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hg)]

#print axioms frontier
#print axioms telescope
#print axioms wager
end LatePlanningCheck
