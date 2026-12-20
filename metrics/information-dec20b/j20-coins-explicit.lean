import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ExplicitFeedback
open Finset

/-- Average over a uniform raw word, prior to canonicalization. The bound
is required on nonempty sign products only. -/
theorem uniform_test {I X : Type*} (s : Finset I) (raw : Finset X)
    (f : I → X → ℝ) (a δ : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ δ)
    (bias : ∀ t ∈ s.powerset, t.Nonempty →
      (∑ x ∈ raw, ∏ i ∈ t, f i x) ≤ δ * raw.card) :
    (∑ x ∈ raw, ∏ i ∈ s, (1 + a * f i x)) ≤
      raw.card + δ * raw.card * (1+a)^s.card := by
  classical
  simp only [prod_one_add, prod_mul_distrib, prod_const]
  rw [sum_comm]
  calc
    _ ≤ ∑ t ∈ s.powerset, ((if t = ∅ then (raw.card : ℝ) else 0) +
          δ * raw.card * a^t.card) := by
      apply sum_le_sum
      intro t ht
      by_cases h : t = ∅
      · subst t
        simp
        exact mul_nonneg hd (Nat.cast_nonneg _)
      · rw [if_neg h, zero_add, ← mul_sum, mul_comm (δ * raw.card)]
        exact mul_le_mul_of_nonneg_left (bias t ht (nonempty_iff_ne_empty.mpr h))
          (pow_nonneg ha _)
    _ = _ := by
      have hpow : (∑ t ∈ s.powerset, a^t.card) = (1+a)^s.card := by
        simpa only [prod_const] using (prod_one_add (f := fun _ : I => a) s).symm
      rw [sum_add_distrib, ← mul_sum, hpow]
      simp

theorem score_lower (z : ℝ) (lo : -(1/2 : ℝ) ≤ z) :
    z - 2*z^2 ≤ Real.log (1+z) := by
  have hp : 0 < 1+z := by linarith
  apply le_trans _ (Real.one_sub_inv_le_log_of_pos hp)
  apply le_of_mul_le_mul_right _ hp
  rw [sub_mul (1 : ℝ) _ _, inv_mul_cancel₀ hp.ne']
  nlinarith [mul_nonneg (sq_nonneg z) (show 0 ≤ 1+2*z by linarith)]

#print axioms uniform_test
#print axioms score_lower
end ExplicitFeedback
