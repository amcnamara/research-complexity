import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedLoss

/-- In the vertex order i < j, the larger magnitude has either
    positive sign at j or negative sign at i. -/
theorem pair_loss (x y paid : ℝ) (h : paid = y ∨ paid = -x) :
    4 * max (x - y) 0 ≤ 4 * (max |x| |y| - paid) := by
  have a := (le_abs_self x).trans (le_max_left |x| |y|)
  have b := (le_abs_self y).trans (le_max_right |x| |y|)
  have c := (neg_le_abs x).trans (le_max_left |x| |y|)
  have d := (neg_le_abs y).trans (le_max_right |x| |y|)
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  apply max_le <;> rcases h with h | h <;> linarith

/-- At a threshold, every high entry misplaced before the cut pairs with
    every low entry misplaced after it. Here the two sets have equal size. -/
theorem cut_pairs {α : Type} (high low : Finset α) (inv : Finset (α × α))
    (h : high.card = low.card) (sub : high ×ˢ low ⊆ inv) :
    (high.card : ℝ) ^ 2 ≤ (inv.card : ℝ) := by
  have c := Finset.card_le_card sub
  rw [Finset.card_product, ← h, ← pow_two] at c
  exact_mod_cast c

/-- Weighted threshold cuts control the square of the total displacement. -/
theorem sort_bound {α : Type} (s : Finset α) (gap k inv : α → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ gap i)
    (pairs : ∀ i ∈ s, k i ^ 2 ≤ inv i) :
    (2 * ∑ i ∈ s, gap i * k i) ^ 2 ≤
      4 * (∑ i ∈ s, gap i) * ∑ i ∈ s, gap i * inv i := by
  have h : (∑ i ∈ s, gap i * k i) ^ 2 ≤
      (∑ i ∈ s, gap i) * ∑ i ∈ s, gap i * k i ^ 2 := by
    apply Finset.sum_sq_le_sum_mul_sum_of_sq_eq_mul s nonneg
    · exact fun i hi => mul_nonneg (nonneg i hi) (sq_nonneg _)
    · intro i _
      ring
  rw [mul_pow, show (2:ℝ)^2 = 4 by norm_num, mul_assoc 4]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  refine h.trans (mul_le_mul_of_nonneg_left (Finset.sum_le_sum ?_)
    (Finset.sum_nonneg nonneg))
  exact fun i hi => mul_le_mul_of_nonneg_left (pairs i hi) (nonneg i hi)

/-- An interval of radius 1/8 cannot contain both values of the pivot bit. -/
theorem flip (x c d : ℝ) (h : 1 / 4 < |d|)
    (h0 : |x - c| ≤ 1 / 8) : 1 / 8 < |(x + d) - c| := by
  by_contra! h1
  rcases abs_le.mp h0 with ⟨h0, h0'⟩
  rcases abs_le.mp h1 with ⟨h1, h1'⟩
  exact (not_le.mpr h) (abs_le.mpr ⟨by linarith, by linarith⟩)

/-- Passing to a vertex can double the allowed loss. At least half the
    convex weight remains, even if the price was picked after the mask. -/
theorem fractional {α : Type} [DecidableEq α] (s : Finset α)
    (μ loss : α → ℝ) (t : ℝ) (ht : 0 < t)
    (mass : ∑ i ∈ s, μ i = 1) (hμ : ∀ i ∈ s, 0 ≤ μ i)
    (hl : ∀ i ∈ s, 0 ≤ loss i)
    (cost : (∑ i ∈ s, μ i * loss i) ≤ t) :
    1 / 2 ≤ ∑ i ∈ s, if loss i ≤ 2 * t then μ i else 0 := by
  have bound : (∑ i ∈ s, μ i) * (2 * t) ≤
      (∑ i ∈ s, μ i * loss i) +
      (∑ i ∈ s, if loss i ≤ 2 * t then μ i else 0) * (2 * t) := by
    rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i hi
    split
    · linarith [mul_nonneg (hμ i hi) (hl i hi)]
    · rename_i h
      linarith [mul_le_mul_of_nonneg_left (le_of_not_ge h) (hμ i hi)]
  rw [mass] at bound
  apply le_of_mul_le_mul_right _ (show 0 < 2 * t by linarith)
  linarith

#print axioms pair_loss
#print axioms cut_pairs
#print axioms sort_bound
#print axioms flip
#print axioms fractional
end MixedLoss
