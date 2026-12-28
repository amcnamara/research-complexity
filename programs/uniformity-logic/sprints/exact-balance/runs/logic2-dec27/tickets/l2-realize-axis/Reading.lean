import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

open Finset

namespace RowObservation

/-- One column of the binomial transform, with k = N-1 and index i from the front. -/
theorem oneColumn (k i : ℕ) (hi : i ≤ k) (q : ℝ) :
    ∑ l ∈ range (k+1), (1-q)^l * q^(k-l) * ((k-i).choose l : ℝ) = q^i := by
  have cut : range (k-i+1) ⊆ range (k+1) := range_mono (by omega)
  rw [← sum_subset cut (by
    intro l _ hl
    simp only [mem_range] at hl
    rw [Nat.choose_eq_zero_of_lt (show k-i < l by omega)]
    simp)]
  calc
    _ = (∑ l ∈ range (k-i+1), (1-q)^l * q^(k-i-l) * ((k-i).choose l : ℝ)) * q^i := by
      rw [sum_mul]
      refine sum_congr rfl ?_
      intro l hl
      rw [mem_range] at hl
      rw [show k-l = k-i-l + i by omega, pow_add]
      ring
    _ = q^i := by rw [← add_pow, sub_add_cancel, one_pow, one_mul]

/-- The small-degree tests determine the corresponding part of an evaluation.
The unknown tests enter only in the tail of the outer sum. -/
theorem prefixTransform (k m : ℕ) (h : m ≤ k+1) (c : ℕ → ℝ) (q : ℝ) :
    ∑ l ∈ range (k+1), (1-q)^l * q^(k-l) *
      (∑ i ∈ range m, c i * ((k-i).choose l : ℝ))
      = ∑ i ∈ range m, c i * q^i := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i hi
  rw [mem_range] at hi
  rw [← oneColumn k i (by omega) q, mul_sum]
  refine sum_congr rfl ?_
  intro l _
  ring

/-- Control evaluation using only an error bound on the first m+1 tests
and a coarser absolute bound on larger indices. -/
theorem evaluation (k m : ℕ) (h : m ≤ k) (c : ℕ → ℝ) (q A B : ℝ)
    (hq : 0 ≤ q) (hq' : q ≤ 1) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (small : ∀ l ≤ m, |∑ i ∈ range m, c i * ((k-i).choose l : ℝ)| ≤
      A * ((k-m).choose l : ℝ))
    (large : ∀ l ∈ range (k+1), m < l →
      |∑ i ∈ range m, c i * ((k-i).choose l : ℝ)| ≤ B * (k.choose l : ℝ)) :
    (2:ℝ)^m * |∑ i ∈ range m, c i * q^i| ≤
      2^m * A * q^m + B * (2-q)^k := by
  let r (l : ℕ) := (1-q)^l * q^(k-l)
  let t (l : ℕ) := ∑ i ∈ range m, c i * ((k-i).choose l : ℝ)
  have hr : ∀ l, 0 ≤ r l := fun l => mul_nonneg (pow_nonneg (sub_nonneg.mpr hq') _)
    (pow_nonneg hq _)
  have bound (l : ℕ) (hl : l ∈ range (k+1)) :
      (2:ℝ)^m * |t l| ≤ 2^m * A * ((k-m).choose l : ℝ) +
        B * (2:ℝ)^l * (k.choose l : ℝ) := by
    rcases le_or_gt l m with hm | hm
    · apply le_add_of_le_of_nonneg _ (by positivity)
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (small l hm) (by positivity)
    · apply le_add_of_nonneg_of_le (by positivity)
      calc
        _ ≤ 2^m * (B * (k.choose l : ℝ)) :=
          mul_le_mul_of_nonneg_left (large l hl hm) (by positivity)
        _ = B * 2^m * (k.choose l : ℝ) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
          (pow_le_pow_right₀ (by norm_num) hm.le) hb) (by positivity)
  rw [← prefixTransform k m (by omega) c q]
  calc
    (2:ℝ)^m * |∑ l ∈ range (k+1), r l * t l| ≤
        2^m * ∑ l ∈ range (k+1), |r l * t l| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by positivity)
    _ ≤ ∑ l ∈ range (k+1),
        (2^m * A * (r l * ((k-m).choose l : ℝ)) +
         B * ((2*(1-q))^l * q^(k-l) * (k.choose l : ℝ))) := by
      rw [mul_sum]
      apply sum_le_sum
      intro l hl
      rw [abs_mul, abs_of_nonneg (hr l), mul_pow]
      calc
        _ = r l * (2^m * |t l|) := by ring
        _ ≤ _ := (mul_le_mul_of_nonneg_left (bound l hl) (hr l)).trans_eq (by
          unfold r
          ring)
    _ = _ := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← add_pow,
        show 2 * (1-q) + q = 2-q by ring]
      unfold r
      rw [oneColumn k m h q]

end RowObservation

#print axioms RowObservation.oneColumn
#print axioms RowObservation.prefixTransform
#print axioms RowObservation.evaluation
