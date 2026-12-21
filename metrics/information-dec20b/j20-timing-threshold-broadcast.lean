import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace FirstExit

-- Each accepted digit interval lies wholly below the threshold.
-- For an exit at a first absent prefix the represented interval is [l,r].
theorem only_boundary (l y r x : ℕ) (hl : l ≤ y) (hr : y ≤ r)
    (different : ¬(r < x ↔ y ≤ x)) :
    l ≤ x ∧ x ≤ r := by
  by_cases a : y ≤ x
  · exact ⟨hl.trans a, le_of_not_gt (fun h => different (iff_of_true h a))⟩
  · exact False.elim (different (iff_of_false (fun h => a (hr.trans h.le)) a))

-- Summing per-input routing errors under the actual population.
theorem weighted {ι : Type*} (s : Finset ι) (p a b miss collision : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i)
    (localBound : ∀ i ∈ s, |a i - b i| ≤ miss i + collision i) :
    |(∑ i ∈ s, p i * a i) - ∑ i ∈ s, p i * b i| ≤
      (∑ i ∈ s, p i * miss i) + ∑ i ∈ s, p i * collision i := by
  rw [← sum_sub_distrib, ← sum_add_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum ?_
  intro i hi
  rw [← mul_sub, abs_mul, abs_of_nonneg (hp i hi), ← mul_add]
  exact mul_le_mul_of_nonneg_left (localBound i hi) (hp i hi)

theorem risk (err τ e v : ℝ) (h : |err| ≤ 3*τ + e)
    (he : 0 ≤ e) (he' : e ≤ 1) :
    v + err^2 ≤ v + 18 * τ^2 + 2 * e := by
  have h2 := mul_self_le_mul_self (abs_nonneg err) h
  rw [← sq, sq_abs] at h2
  nlinarith [sq_nonneg (3*τ-e), mul_le_mul_of_nonneg_right he' he]

#print axioms only_boundary
#print axioms weighted
#print axioms risk
end FirstExit
