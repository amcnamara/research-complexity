import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SignedPayment
open Finset

/-- The positive body contains a translate of the target, so its orbit
average is at least that of the target. -/
theorem margin (a b c K α ξ : ℝ) (hc : 0 < c) (ha : c ≤ a)
    (pos : 0 ≤ K/c - α) (slack : ξ ≤ (1 + α) * a - b) :
    K + ξ - α * c ≤ (1 + K/c) * a - b := by
  have h := mul_le_mul_of_nonneg_left ha pos
  have hk := div_mul_cancel₀ K hc.ne'
  linarith

variable {I J : Type*}

/-- Bound the negative part of a price-balanced difference by the
defect from the chosen maximizing point and the negative slack. -/
theorem one (rows : Finset I) (f slack : I → ℝ) (gap reading : ℝ)
    (pos : ∀ i ∈ rows, 0 ≤ slack i) (g : 0 ≤ gap)
    (identity : reading = (∑ i ∈ rows, f i * slack i) - gap) :
    max (-reading) 0 ≤ gap + ∑ i ∈ rows, max (-(f i)) 0 * slack i := by
  have hn : -(∑ i ∈ rows, f i * slack i) ≤
      ∑ i ∈ rows, max (-(f i)) 0 * slack i := by
    rw [← sum_neg_distrib]
    apply sum_le_sum
    intro i hi
    rw [← neg_mul]
    exact mul_le_mul_of_nonneg_right (le_max_left _ _) (pos i hi)
  apply max_le
  · linarith
  · exact add_nonneg g (sum_nonneg fun i hi =>
      mul_nonneg (le_max_right _ _) (pos i hi))

/-- Fractionally partitioning a list cannot increase its negative payment. -/
theorem partition (pieces : Finset I) (labels : Finset J)
    (original : I → ℝ) (weights : J → I → ℝ) (final : J → ℝ)
    (nonneg : ∀ j ∈ labels, ∀ i ∈ pieces, 0 ≤ weights j i)
    (budget : ∀ i ∈ pieces, ∑ j ∈ labels, weights j i ≤ 1)
    (assigned : ∀ j ∈ labels,
      final j = ∑ i ∈ pieces, weights j i * original i) :
    (∑ j ∈ labels, max (-(final j)) 0) ≤
      ∑ i ∈ pieces, max (-(original i)) 0 := by
  calc
    _ ≤ ∑ j ∈ labels, ∑ i ∈ pieces, weights j i * max (-(original i)) 0 := by
      apply sum_le_sum
      intro j hj
      apply max_le
      · rw [assigned j hj, ← sum_neg_distrib]
        apply sum_le_sum
        intro i hi
        rw [← mul_neg]
        exact mul_le_mul_of_nonneg_left (le_max_left _ _) (nonneg j hj i hi)
      · exact sum_nonneg fun i hi =>
          mul_nonneg (nonneg j hj i hi) (le_max_right _ _)
    _ ≤ _ := by
      rw [sum_comm]
      apply sum_le_sum
      intro i hi
      rw [← sum_mul]
      simpa using mul_le_mul_of_nonneg_right (budget i hi)
        (le_max_right (-(original i)) 0)

/-- Splitting and misassigning price amounts have separate charges. -/
theorem loss (need K paid negative split shifted moved : ℝ)
    (margin : K + 1/800 ≤ need) (meets : need ≤ paid)
    (entry : paid ≤ negative + split + shifted)
    (assign : shifted ≤ K + moved) :
    1/800 ≤ negative + split + moved := by
  linarith

#print axioms margin
#print axioms one
#print axioms partition
#print axioms loss
end SignedPayment
