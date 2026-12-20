import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RotationProfile
open Finset

/-- For one distinguishing column g, rows f and h with the same
threshold profile cannot take strongly separated values near zero. -/
theorem shared {ι : Type*} [Fintype ι] (f h g : ι → ℝ) (s : ℝ)
    (hs : 0 < s) (hf : ∀ i, 0 ≤ f i)
    (hg : ∀ i, 0 ≤ g i ∧ g i ≤ 1) (hh : ∀ i, 0 ≤ h i ∧ h i ≤ 2)
    (profile : ∀ i, s < h i → s < f i)
    (small : ∑ i, f i * g i ≤ s ^ 2) :
    ∑ i, h i * g i ≤ Fintype.card ι * (2*s) := by
  have each (i : ι) : h i * g i ≤ 2*s := by
    by_cases hot : s < h i
    · have one : f i * g i ≤ s ^ 2 :=
        (single_le_sum (f := fun j => f j * g j)
          (fun j _ => mul_nonneg (hf j) (hg j).1) (mem_univ i)).trans small
      have low : g i ≤ s := by
        by_contra! big
        have more := mul_lt_mul_of_pos_right (profile i hot) (hs.trans big)
        nlinarith [mul_lt_mul_of_pos_left big hs]
      exact mul_le_mul (hh i).2 low (hg i).1 (by norm_num)
    · have v := mul_le_mul_of_nonneg_left (hg i).2 (hh i).1
      linarith
  simpa using sum_le_sum (s := univ) (fun i _ => each i)

/-- Product of normalized directions squared after removing the first
direction, in terms of their initial dot product. -/
theorem angle (u : ℝ) (hl : 0 ≤ u) (hu : u ≤ 1) :
    (2 - 2*u)/2 ≤ 1-u^2 := by
  nlinarith [mul_nonneg hl (sub_nonneg.mpr hu)]

#print axioms shared
#print axioms angle
end RotationProfile
