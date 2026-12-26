import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OrderingTruncation

open Finset

/-- u and v are normalized coefficients at the preceding level.
The absent second contribution at the last gap is zero. -/
theorem splitBound (u v w : ℝ) (j t : ℕ)
    (hu : |u| ≤ 2^t) (hv : |v| ≤ 2^t)
    (hw : ((j : ℝ) + 1) * w = u - v) : |w| ≤ 2^(t+1) := by
  have h : 1 ≤ (j : ℝ) + 1 := le_add_of_nonneg_left (Nat.cast_nonneg _)
  calc
    |w| ≤ ((j : ℝ) + 1) * |w| := le_mul_of_one_le_left (abs_nonneg _) h
    _ = |u - v| := by rw [← hw, abs_mul, abs_of_nonneg (zero_le_one.trans h)]
    _ ≤ |u| + |v| := abs_sub _ _
    _ ≤ 2^(t+1) := by rw [pow_succ]; linarith

/-- Finite average over restrictions with two different prices for a term.
The hypotheses apply only to legal violation columns, and they do not
assume a bound on the magnitudes of their coefficients. -/
theorem clipped {I R : Type*} (s : Finset I) (b : Finset R)
    (p : R → ℝ) (c cap : I → ℝ) (D : ℝ) (Y : I → R → ℝ)
    (hp : ∀ r ∈ b, 0 ≤ p r)
    (norm : ∑ r ∈ b, p r = 1)
    (identity : ∀ r ∈ b, ∑ i ∈ s, c i * Y i r = 1)
    (support : ∀ i ∈ s, ∑ r ∈ b, p r * (if Y i r = 0 then 0 else 1) ≤ cap i)
    (mean : ∀ i ∈ s, ∑ r ∈ b, p r * |Y i r| ≤ cap i * D) :
    1 ≤ ∑ i ∈ s, cap i * min 1 (D * |c i|) := by
  let f (i : I) (r : R) := min 1 |c i * Y i r|
  have positive (i : I) (r : R) : 0 ≤ f i r := le_min zero_le_one (abs_nonneg _)
  have each (r : R) (hr : r ∈ b) : 1 ≤ ∑ i ∈ s, f i r := by
    by_cases some : ∃ i ∈ s, 1 ≤ |c i * Y i r|
    · obtain ⟨i, hi, big⟩ := some
      exact (le_min le_rfl big).trans (single_le_sum (fun j _ => positive j r) hi)
    · have small (i : I) (hi : i ∈ s) : |c i * Y i r| ≤ 1 :=
        le_of_not_gt fun h => some ⟨i, hi, h.le⟩
      calc
        1 = ∑ i ∈ s, c i * Y i r := (identity r hr).symm
        _ ≤ ∑ i ∈ s, f i r := sum_le_sum fun i hi =>
          le_min ((le_abs_self _).trans (small i hi)) (le_abs_self _)
  calc
    1 = ∑ r ∈ b, p r := norm.symm
    _ ≤ ∑ r ∈ b, p r * ∑ i ∈ s, f i r :=
      sum_le_sum fun r hr => le_mul_of_one_le_right (hp r hr) (each r hr)
    _ = ∑ i ∈ s, ∑ r ∈ b, p r * f i r := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ i ∈ s, cap i * min 1 (D * |c i|) := by
      refine sum_le_sum fun i hi => ?_
      by_cases h : 1 ≤ D * |c i|
      · rw [min_eq_left h, mul_one]
        refine le_trans (sum_le_sum ?_) (support i hi)
        intro r hr
        apply mul_le_mul_of_nonneg_left _ (hp r hr)
        by_cases z : Y i r = 0
        · simp [f, z]
        · rw [if_neg z]; exact min_le_left _ _
      · rw [min_eq_right (le_of_not_ge h), ← mul_assoc]
        apply le_trans _ (mul_le_mul_of_nonneg_right (mean i hi) (abs_nonneg _))
        rw [sum_mul]
        refine sum_le_sum fun r hr => ?_
        rw [mul_assoc, mul_comm |Y i r|, ← abs_mul]
        exact mul_le_mul_of_nonneg_left (min_le_right _ _) (hp r hr)

#print axioms splitBound
#print axioms clipped

end OrderingTruncation
