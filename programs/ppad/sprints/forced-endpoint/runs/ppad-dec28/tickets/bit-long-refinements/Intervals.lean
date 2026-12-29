import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Subset expansion, with one source factor separated from the ordinary
boundary factors, and the absolute charge of *every* degree in a band. -/
namespace LongRefinements
open Finset
variable {I : Type*} [DecidableEq I]

theorem expand (s : Finset I) (x : ℝ) (c : I → ℝ) :
    (∑ t ∈ s.powerset.erase ∅, x ^ t.card * ∏ i ∈ t, c i) =
    (∏ i ∈ s, (1 + x * c i)) - 1 := by
  rw [prod_one_add, ← sum_erase_add _ _ (show ∅ ∈ s.powerset by simp)]
  simp [prod_mul_distrib]

theorem separate (s : Finset I) (x y : ℝ) (c : I → ℝ) :
    (∑ t ∈ s.powerset.erase ∅, y * x ^ (t.card - 1) * ∏ i ∈ t, c i) * x =
    y * ((∏ i ∈ s, (1 + x * c i)) - 1) := by
  rw [← expand, sum_mul, mul_sum]
  refine sum_congr rfl ?_
  intro t ht
  have h := card_pos.mpr (nonempty_iff_ne_empty.mpr (mem_erase.mp ht).1)
  have e : x ^ (t.card - 1) * x = x ^ t.card := by
    rw [← pow_succ, Nat.sub_add_cancel h]
  rw [← e]
  ring

/-- One factor of the signed change comes from the local sources.
The remaining powers use only the ordinary boundary expansion. -/
theorem response (s : Finset I) (x : ℝ) (c : I → ℝ)
    (hit : ∃ i ∈ s, x * c i = 1) :
    (∑ t ∈ s.powerset.erase ∅, x * (-x) ^ (t.card - 1) * ∏ i ∈ t, c i) = 1 := by
  obtain ⟨i, hi, h⟩ := hit
  have nz : x ≠ 0 := fun hx => by simp [hx] at h
  have e : 1 + -x * c i = 0 := by rw [neg_mul, h, add_neg_cancel]
  apply mul_right_cancel₀ (neg_ne_zero.mpr nz)
  rw [separate, prod_eq_zero hi e]
  ring

/-- A bound for the total mass per unit source change, per sign, per band.
Here c is the reciprocal vector at index zero, T is the lower endpoint
and m is the cost of one ordinary boundary expansion. -/
theorem price (s : Finset I) (m T : ℝ) (hm : 0 < m) (c : I → ℝ)
    (hc : ∀ i ∈ s, 0 ≤ c i ∧ c i ≤ 1 / T) :
    (∑ t ∈ s.powerset.erase ∅, m ^ (t.card - 1) * ∏ i ∈ t, c i) ≤
    ((1 + m / T) ^ s.card - 1) / m := by
  apply (le_div_iff₀ hm).mpr
  have h := separate s m 1 c
  simp only [one_mul] at h
  rw [h, ← prod_const]
  refine sub_le_sub ?_ le_rfl
  apply prod_le_prod
  · exact fun i hi => add_nonneg zero_le_one (mul_nonneg hm.le (hc i hi).1)
  · intro i hi
    refine add_le_add le_rfl ?_
    simpa only [← mul_div_assoc, mul_one] using
      mul_le_mul_of_nonneg_left (hc i hi).2 hm.le

#print axioms expand
#print axioms separate
#print axioms response
#print axioms price
end LongRefinements
