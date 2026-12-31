import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonRemoval
open Finset

variable {I W : Type} [Fintype I] [Fintype W]

/-- Adding the same correction on active rows leaves both a signed
    difference and its tightness intact. -/
theorem shift (f g u a : W → ℝ) (pos : ∀ w, 0 ≤ u w)
    (support : ∀ w, g w < 0 → a w = 0) :
    (∀ w, 0 ≤ g w + max 0 (-g w)) ∧
    (∀ w, f w + max 0 (-g w) - (g w + max 0 (-g w)) = f w - g w) ∧
    (∑ w, u w * f w) ≤ ∑ w, u w * (f w + max 0 (-g w)) ∧
    (∑ w, a w * (f w + max 0 (-g w))) = ∑ w, a w * f w := by
  refine ⟨fun w => ?_, fun w => ?_, ?_, ?_⟩
  · linarith [le_max_right (0 : ℝ) (-g w)]
  · ring
  · refine sum_le_sum fun w _ => mul_le_mul_of_nonneg_left ?_ (pos w)
    exact le_add_of_nonneg_right (le_max_left _ _)
  · refine sum_congr rfl fun w _ => ?_
    by_cases h : g w < 0
    · simp [support w h]
    · rw [max_eq_left (neg_nonpos.mpr (le_of_not_gt h)), add_zero]

/-- Compute the two total signed evaluations on the target from the
    price balance and contacts. No sign assumption on the individual terms. -/
theorem balance (dQ dR : I → W → ℝ) (q r c ell : W → ℝ)
    (pair : ∀ w, r w = q w + c w)
    (zero : ∑ w, ell w * c w = 0)
    (total : ∀ w, ∑ i, (dQ i w + dR i w) = ell w)
    (tightQ : ∀ i, ∑ w, dQ i w * q w = 0)
    (tightR : ∀ i, ∑ w, dR i w * r w = 0) :
    (∑ i, ∑ w, dQ i w * c w) = (∑ w, ell w * q w) ∧
    (∑ i, ∑ w, dR i w * c w) = -(∑ w, ell w * q w) := by
  have eval (h : W → ℝ) :
      (∑ i, ∑ w, dQ i w * h w) + (∑ i, ∑ w, dR i w * h w) =
      ∑ w, ell w * h w := by
    rw [← sum_add_distrib]
    simp_rw [← sum_add_distrib, ← add_mul]
    rw [sum_comm]
    simp_rw [← sum_mul, total]
  have tq := eval q
  have tr := eval r
  have tc := eval c
  simp_rw [tightQ, sum_const_zero] at tq
  simp_rw [tightR, sum_const_zero] at tr
  simp_rw [pair, mul_add, sum_add_distrib] at tr
  simp_rw [tightQ, sum_const_zero] at tr
  constructor <;> linarith

/-- A contact for one body tests its paired point in the other block
    when the same multipliers act on both blocks. -/
theorem sign (f g h x : W → ℝ)
    (slack : 0 ≤ ∑ w, f w * (h w - x w))
    (active : ∀ w, g w * (h w - x w) = 0)
    (price : ∑ w, (f w - g w) * x w = 0) :
    0 ≤ ∑ w, (f w - g w) * h w := by
  have diff : (∑ w, (f w - g w) * h w) - (∑ w, (f w - g w) * x w) =
      ∑ w, f w * (h w - x w) := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun w _ => ?_
    linarith [active w]
  linarith

#print axioms shift
#print axioms balance
#print axioms sign
end CommonRemoval
