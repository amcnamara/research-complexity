import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CliqueCut
open Finset

variable {I L : Type*} [Fintype I] [Fintype L]

/-- Signed interpolation on nonnegative vector values of fixed total mass.
    The bound has no dependence on the number of pieces. -/
theorem interpolate (v : L → I → ℝ) (w : L → ℝ) (f g : I → ℝ)
    (a b : ℝ) (nonneg : ∀ l i, 0 ≤ v l i) (mass : ∀ l, ∑ i, v l i = a)
    (size : ∀ l, |w l| ≤ b)
    (interp : ∀ i, f i - g i = ∑ l, w l * v l i) :
    ∑ i, |f i - g i| ≤ (Fintype.card L : ℝ) * (b * a) := by
  calc
    _ ≤ ∑ i, ∑ l, b * v l i := by
      apply sum_le_sum
      intro i _
      rw [interp i]
      apply le_trans (abs_sum_le_sum_abs _ _)
      apply sum_le_sum
      intro l _
      rw [abs_mul, abs_of_nonneg (nonneg l i)]
      exact mul_le_mul_of_nonneg_right (size l) (nonneg l i)
    _ = _ := by
      rw [sum_comm]
      simp_rw [← mul_sum, mass]
      simp
      ring

/-- Zero sets at one and two hits determine even coefficients outside the
    hit set. u and v are distinct hit labels, a and b are other labels. -/
theorem rigid (z u v a b uv ua ub va vb ab : ℝ)
    (hu : z + u = 0) (hv : z + v = 0) (huv : z + u + v + uv = 0)
    (hua : z + u + a + ua = 0) (hub : z + u + b + ub = 0)
    (hva : z + v + a + va = 0) (hvb : z + v + b + vb = 0)
    (huva : z + u + v + a + uv + ua + va = 0)
    (huvb : z + u + v + b + uv + ub + vb = 0)
    (huab : z + u + a + b + ua + ub + ab = 0) :
    u = -z ∧ v = -z ∧ uv = z ∧ a = 0 ∧ b = 0 ∧
    ua = 0 ∧ ub = 0 ∧ va = 0 ∧ vb = 0 ∧ ab = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- At one word the same channel can be used with two unrelated
    nonnegative denominators, without lower bounds on their scales. -/
theorem cross (d e a b n m y δ : ℝ) (hd : 0 ≤ d) (he : 0 ≤ e)
    (left : d * a = n) (right : e * b = m)
    (close : |b - y * a| ≤ δ * a) :
    |m*d - y*(n*e)| ≤ δ * (n*e) := by
  rw [← right, ← left, show e*b*d - y*(d*a*e) = (b-y*a)*(d*e) by ring,
    abs_mul, abs_of_nonneg (mul_nonneg hd he)]
  exact (mul_le_mul_of_nonneg_right close (mul_nonneg hd he)).trans_eq (by ring)

#print axioms interpolate
#print axioms rigid
#print axioms cross
end CliqueCut
