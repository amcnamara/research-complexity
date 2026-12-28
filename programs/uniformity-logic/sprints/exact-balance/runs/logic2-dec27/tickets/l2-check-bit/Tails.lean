import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset

namespace BitReview

-- A single centered statistic is shared across thresholds. If every
-- high-low pair is separated by 2*w, the smaller tail has mass <= 1/4.
theorem twoTails (allSeeds low high : Finset ℕ) (d : ℕ → ℤ) {w : ℤ}
    (pos : 0 < w) (lsub : low ⊆ allSeeds) (hsub : high ⊆ allSeeds)
    (budget : 2 * (∑ s ∈ allSeeds, d s ^ 2) ≤ (allSeeds.card : ℤ) * w ^ 2)
    (gap : ∀ x ∈ low, ∀ y ∈ high, 2*w ≤ d y - d x) :
    4 * min low.card high.card ≤ allSeeds.card := by
  let m := min low.card high.card
  change 4 * m ≤ _
  by_cases empty : m = 0
  · omega
  have mpos : 0 < (m : ℤ) := by omega
  obtain ⟨a, al, ac⟩ := exists_subset_card_eq (show m ≤ low.card from min_le_left _ _)
  obtain ⟨b, bh, bc⟩ := exists_subset_card_eq (show m ≤ high.card from min_le_right _ _)
  have dis : Disjoint a b := by
    apply disjoint_left.mpr
    intro x ha hb
    have h := gap x (al ha) x (bh hb)
    omega
  have bound : (∑ x ∈ a, d x^2) + (∑ y ∈ b, d y^2) ≤
      ∑ z ∈ allSeeds, d z^2 := by
    rw [← sum_union dis]
    exact sum_le_sum_of_subset_of_nonneg
      (union_subset (al.trans lsub) (bh.trans hsub)) (fun _ _ _ => sq_nonneg _)
  have pairs :
      ∑ _x ∈ a, ∑ _y ∈ b, 2*w^2 ≤
      ∑ x ∈ a, ∑ y ∈ b, (d x^2 + d y^2) := by
    apply sum_le_sum
    intro x hx
    apply sum_le_sum
    intro y hy
    have sep := gap x (al hx) y (bh hy)
    have h := mul_self_le_mul_self (by omega : 0 ≤ 2*w) sep
    nlinarith only [h, sq_nonneg (d x + d y)]
  simp only [sum_add_distrib, sum_const, ac, bc, nsmul_eq_mul, ← mul_sum] at pairs
  have lower : (m : ℤ) * (2*w^2) ≤ (∑ x ∈ a, d x^2) + (∑ y ∈ b, d y^2) := by
    apply Int.le_of_mul_le_mul_left _ mpos
    linarith only [pairs]
  have result : 4 * (m : ℤ) ≤ allSeeds.card := by
    apply Int.le_of_mul_le_mul_left _ (by positivity : 0 < w^2)
    linarith only [lower, bound, budget]
  omega

theorem fromMoment (q U A N V : ℤ)
    (n : 0 ≤ N) (moment : V = N*(2*q^2)*A*(U-A)) :
    2*V ≤ N*(q*U)^2 := by
  have slack : 0 ≤ N*q^2*(U-2*A)^2 := by positivity
  linarith only [moment, slack]

-- A zero below and a one above would each require a tail larger
-- than one third, even with arbitrary bit choices in the promise gap.
theorem noReversal (allSeeds low high : Finset ℕ) (d : ℕ → ℤ) {w : ℤ}
    (pos : 0 < w) (lsub : low ⊆ allSeeds) (hsub : high ⊆ allSeeds)
    (budget : 2 * (∑ s ∈ allSeeds, d s ^ 2) ≤ (allSeeds.card : ℤ) * w ^ 2)
    (gap : ∀ x ∈ low, ∀ y ∈ high, 2*w ≤ d y - d x)
    (zeroBelow : allSeeds.card < 3 * low.card)
    (oneAbove : allSeeds.card < 3 * high.card) : False := by
  have small := twoTails allSeeds low high d pos lsub hsub budget gap
  omega

#print axioms noReversal
#print axioms twoTails
#print axioms fromMoment
end BitReview
