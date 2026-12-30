import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Arithmetic used by the adaptive rank restriction. The pivot degeneration,
   register choice and protocol argument are in the accompanying note. -/
namespace AdaptiveRank
open Finset

/-- A nonnegative prefix surplus is preserved under decreasing weights,
    with a remainder that also works for signed weights. -/
theorem prefixWeighted (d f : ℕ → ℝ) (anti : Antitone d)
    (hf : ∀ k, 0 ≤ ∑ i ∈ range k, f i) (m : ℕ) :
    d m * (∑ i ∈ range m, f i) ≤ ∑ i ∈ range m, d i * f i := by
  induction m with
  | zero => simp
  | succ m ih =>
    have step := mul_le_mul_of_nonneg_right (anti (Nat.le_succ m)) (hf (m+1))
    simp only [sum_range_succ] at step ⊢
    linarith

/-- Convert a prefix majorant into the weighted comparison. One can keep
    d zero beyond the last entry and the majorant constant in prefix sum. -/
theorem energy (d e : ℕ → ℝ) (A : ℝ) (anti : Antitone d)
    (nonneg : ∀ i, 0 ≤ d i)
    (major : ∀ k, (∑ i ∈ range k, d i) ≤ A * (∑ i ∈ range k, e i)) (m : ℕ) :
    (∑ i ∈ range m, d i * d i) ≤ A * ∑ i ∈ range m, d i * e i := by
  have hf : ∀ k, 0 ≤ ∑ i ∈ range k, (A * e i - d i) := by
    intro k
    rw [sum_sub_distrib, ← mul_sum]
    exact sub_nonneg.mpr (major k)
  have g := le_trans (mul_nonneg (nonneg m) (hf m))
    (prefixWeighted d (fun i => A * e i - d i) anti hf m)
  simp only [mul_sub, mul_left_comm (d _) A, sum_sub_distrib, ← mul_sum] at g
  exact sub_nonneg.mp g

/-- A loss of l bits buying a rank drop of l * a / 12
    can be paid out of 24 times the drop in square root. -/
theorem pay {a b l : ℝ} (ha : 0 < a)
    (drop : l * a ≤ 12 * (a^2 - b^2)) : l ≤ 24 * (a - b) := by
  apply le_of_mul_le_mul_right _ ha
  nlinarith [sq_nonneg (a-b)]

/-- The round/rank product after summing the charges and using Cauchy. -/
theorem rounds {gap S p R : ℝ} (hg : 0 ≤ gap) (charge : gap ≤ 24 * S)
    (cauchy : S^2 ≤ p * R) : gap^2 ≤ 576 * (p * R) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr charge) (show 0 ≤ 24 * S + gap by linarith)]

end AdaptiveRank
