import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace LowCross
open Finset

/-- The target t lies under the common cap c. Clip the weighted
contributions individually, without any renormalization. -/
theorem clip {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (c t : ℝ) (hc : 0 ≤ c) (ht : t ≤ c) (hw : ∀ i ∈ s, 0 ≤ w i) :
    |(∑ i ∈ s, min (w i) c) - t| ≤ |(∑ i ∈ s, w i) - t| := by
  by_cases h : ∀ i ∈ s, w i ≤ c
  · have e : ∑ i ∈ s, min (w i) c = ∑ i ∈ s, w i :=
      sum_congr rfl fun i hi => min_eq_left (h i hi)
    rw [e]
  · push_neg at h
    obtain ⟨i, hi, hu⟩ := h
    have hlow : t ≤ ∑ j ∈ s, min (w j) c := by
      apply le_trans _ (single_le_sum (f := fun j => min (w j) c)
        (fun j hj => le_min (hw j hj) hc) hi)
      change t ≤ min (w i) c
      rw [min_eq_right hu.le]
      exact ht
    have hhigh : ∑ j ∈ s, min (w j) c ≤ ∑ j ∈ s, w j :=
      sum_le_sum (fun _ _ => min_le_left _ _)
    rw [abs_of_nonneg (sub_nonneg.mpr hlow),
        abs_of_nonneg (sub_nonneg.mpr (hlow.trans hhigh))]
    exact sub_le_sub_right hhigh _

/-- Given squared correlation sum B over distinct rows in each
prototype class, Cauchy controls the sum over all rows. -/
theorem prototypes {ι : Type*} (s : Finset ι) (z : ι → ℝ)
    (B : ℝ) (hb : ∑ i ∈ s, (z i)^2 ≤ B) :
    (∑ i ∈ s, z i)^2 ≤ (s.card : ℝ)*B := by
  have h := sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) z
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at h
  exact h.trans (mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg _))

theorem force (c d b n : ℝ) (hd : 0 ≤ d) (hn : 0 ≤ n)
    (h : 2*d ≤ c) (he : c ≤ d+b) :
    n*d^2 ≤ n*b^2 := by
  have hdb : d ≤ b := by linarith
  exact mul_le_mul_of_nonneg_left (by nlinarith) hn

#print axioms clip
#print axioms prototypes
#print axioms force
end LowCross
