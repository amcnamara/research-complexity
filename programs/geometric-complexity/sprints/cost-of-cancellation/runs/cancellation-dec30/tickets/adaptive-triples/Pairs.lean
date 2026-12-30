import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace AdaptiveTriples

open Finset

/-- Given the two-row overlap bounds, the whole list pays half the
pair cost per row. No independence between the different pairs is used. -/
theorem pairBound {ι : Type*} (A : Finset ι) (f : ι → ℝ) (c : ℝ)
    (hA : 2 ≤ A.card)
    (pairs : ∀ i ∈ A, ∀ j ∈ A, i ≠ j → c ≤ f i + f j) :
    (A.card : ℝ) * (c / 2) ≤ ∑ i ∈ A, f i := by
  classical
  by_cases small : ∃ i ∈ A, f i < c / 2
  · obtain ⟨i, hi, low⟩ := small
    have hrest : ∀ j ∈ A.erase i, c - f i ≤ f j := by
      intro j hj
      obtain ⟨ne, hj'⟩ := Finset.mem_erase.mp hj
      linarith only [pairs i hi j hj' (Ne.symm ne)]
    have h := Finset.sum_le_sum hrest
    rw [Finset.sum_const, nsmul_eq_mul] at h
    have hcard : ((A.erase i).card : ℝ) + 1 = (A.card : ℝ) := by
      exact_mod_cast Finset.card_erase_add_one hi
    have hsize : (2 : ℝ) ≤ (A.card : ℝ) := by exact_mod_cast hA
    have keep : 0 ≤ ((A.erase i).card : ℝ) - 1 := by linarith only [hsize, hcard]
    have extra := mul_nonneg keep (sub_nonneg.mpr low.le)
    rw [← Finset.sum_erase_add _ _ hi, ← hcard]
    linarith only [h, extra]
  · have all : ∀ i ∈ A, c / 2 ≤ f i :=
      fun i hi => le_of_not_gt (fun h => small ⟨i, hi, h⟩)
    simpa only [Finset.sum_const, nsmul_eq_mul] using Finset.sum_le_sum all

/-- Simultaneous singletons with one specified common hit suffice when
the two triples are not disjoint. -/
theorem overlap (p : ℝ) (hp : 0 ≤ p) (h : 9 * p ≤ 1) :
    (3 * p * (1 - p)^2)^2 ≤ p * (1 - p)^4 := by
  have pay := mul_nonneg (mul_nonneg hp (sub_nonneg.mpr h)) (show 0 ≤ (1-p)^4 from
    pow_nonneg (by linarith only [h]) _)
  linarith only [pay]

#print axioms pairBound
#print axioms overlap

end AdaptiveTriples
