import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite inequalities used for selection across overlapping partitions. -/
namespace PartSampling
open Finset
variable {ι : Type*}

/-- Merge several factors of the product into an intersection factor.
Here D is the lower cutoff on cell size divided by the old subproduct. -/
theorem merge {K p q c D l : ℝ} (nK : 0 < K) (nq : 0 ≤ q) (nD : 0 ≤ D)
    (cell : p * D ≤ c) (eligible : l ≤ p * q) :
    l * D / K ≤ c / K * q := by
  rw [div_mul_eq_mul_div]
  apply div_le_div_of_nonneg_right _ nK.le
  nlinarith only [mul_le_mul_of_nonneg_right eligible nD,
    mul_le_mul_of_nonneg_right cell nq]

/-- Bound the contribution of one agreement set and first label in (11).
Here u is the conditional single-label probability and a the shared product. -/
theorem paired {u p a t m : ℝ} (np : 0 ≤ p) (na : 0 < a)
    (sparse : m ≤ a * t) :
    m * (u ^ 2 * p / a) ≤ u ^ 2 * p * t := by
  rw [← mul_div_assoc, div_le_iff₀ na]
  nlinarith only [mul_le_mul_of_nonneg_right sparse (show 0 ≤ u ^ 2 * p by positivity)]

/-- Pointwise truncation before taking expectations. -/
theorem clip {x y r b : ℝ} (nr : 0 ≤ r) (nb : 0 < b)
    (le : y ≤ x) :
    b * y ≤ b * r + x ^ 2 + b ^ 2 * (if x ≤ b ∧ r ≤ y then (1 : ℝ) else 0) := by
  split
  · rename_i good
    nlinarith only [mul_le_mul_of_nonneg_left (le.trans good.left) nb.le,
      mul_nonneg nb.le nr, sq_nonneg x]
  · rename_i bad
    by_cases h : x ≤ b
    · have small : y < r := lt_of_not_ge (fun h' => bad ⟨h, h'⟩)
      nlinarith only [mul_le_mul_of_nonneg_left small.le nb.le, sq_nonneg x]
    · have big : b < x := lt_of_not_ge h
      nlinarith only [mul_le_mul_of_nonneg_left le nb.le, mul_nonneg nb.le nr,
        mul_le_mul_of_nonneg_left big.le (nb.trans big).le]

/-- A lower bound on mass after truncation. With r = βM/4 and b = AM,
(11) is stronger than the second moment hypothesis because Aβ = 16. -/
theorem many (S : Finset ι) (w x y : ι → ℝ) {r b : ℝ}
    (nr : 0 ≤ r) (nb : 0 < b)
    (nw : ∀ i ∈ S, 0 ≤ w i) (le : ∀ i ∈ S, y i ≤ x i)
    (mass : ∑ i ∈ S, w i = 1)
    (mean : 3 * r ≤ ∑ i ∈ S, w i * y i)
    (moment : ∑ i ∈ S, w i * x i ^ 2 ≤ b * r) :
    r ≤ b * ∑ i ∈ S, w i * (if x i ≤ b ∧ r ≤ y i then (1 : ℝ) else 0) := by
  have bound : ∀ i ∈ S, b * (w i * y i) ≤
      b * r * w i + w i * x i ^ 2 +
      b ^ 2 * (w i * (if x i ≤ b ∧ r ≤ y i then (1 : ℝ) else 0)) := by
    intro i hi
    linarith only [mul_le_mul_of_nonneg_left (clip nr nb (le i hi)) (nw i hi)]
  have total := sum_le_sum bound
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, mass] at total
  apply le_of_mul_le_mul_left _ nb
  linarith only [total, moment, mul_le_mul_of_nonneg_left mean nb.le]

#print axioms merge
#print axioms paired
#print axioms clip
#print axioms many
end PartSampling
