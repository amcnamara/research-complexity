import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace WalshRaise
open Finset

/-- The squared Fourier majorant is bounded by the signed sum
multiplier on the typical set and by flatness times its tail elsewhere. -/
theorem cut {X : Type} [Fintype X] (energy weight excess : X → ℝ)
    (M K cap tail : ℝ) (mass : ∑ x, weight x = M)
    (pos : ∀ x, 0 ≤ weight x)
    (flat : ∀ x, weight x ≤ K)
    (tailPos : ∀ x, 0 ≤ excess x)
    (split : ∀ x, energy x ≤ cap + excess x)
    (tailSmall : ∑ x, excess x ≤ tail) (hK : 0 ≤ K) :
    ∑ x, energy x * weight x ≤ cap * M + tail * K := by
  calc
    _ ≤ ∑ x, (cap * weight x + excess x * K) := by
      refine sum_le_sum fun x _ => ?_
      have h := mul_le_mul_of_nonneg_right (split x) (pos x)
      have h' := mul_le_mul_of_nonneg_left (flat x) (tailPos x)
      linarith
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, ← sum_mul, mass]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_right tailSmall hK)

/-- Summing the valid root mass over the exterior and label.
Orientations may be wrong on a set costing at most bad in total.
q includes the mixing probability. -/
theorem roots {X : Type} [Fintype X] (q w val err : X → ℝ)
    (beta d loss bad : ℝ)
    (gap : 0 ≤ d) (norm : ∑ x, q x = 1)
    (root : beta ≤ ∑ x, w x)
    (error : ∑ x, err x ≤ bad)
    (point : ∀ x, d * w x - loss * q x - err x ≤ val x) :
    d * beta - loss - bad ≤ ∑ x, val x := by
  have h := sum_le_sum (s := univ) fun x _ => point x
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, norm] at h
  linarith [mul_le_mul_of_nonneg_left root gap]
#print axioms cut
#print axioms roots
end WalshRaise
