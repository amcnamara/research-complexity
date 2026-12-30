import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExceptionalWidth
open Finset

/-- The two orientations of the triangular reflection use opposite tests. -/
theorem shear (A B C a b c : ℝ) :
    (A*(c*b-a)^2 + B*(c*b-a)*b + C*b^2) - (A*a^2 + B*a*b + C*b^2)
      = (c*A+B)*(b*(c*b-2*a)) := by ring

theorem swap (A B C a b : ℝ) :
    (A*b^2 + B*b*a + C*a^2) - (A*a^2 + B*a*b + C*b^2)
      = (C-A)*(a^2-b^2) := by ring

/-- Given the row before and after a reflection, choose one of two
column forms by the sign of k. Only the two nonnegative products
shown are spent, even when either test vanishes. -/
theorem step (q qR k u : ℝ) (delta : qR-q = k*u) :
    q = (if 0 ≤ k then (if 0 ≤ u then q else qR)
                     else (if 0 ≤ u then qR else q))
          + max 0 (-k) * max 0 u + max 0 k * max 0 (-u) := by
  by_cases h : 0 ≤ k
  · rw [if_pos h, max_eq_right h, max_eq_left (neg_nonpos.mpr h)]
    by_cases g : 0 ≤ u
    · rw [if_pos g, max_eq_left (neg_nonpos.mpr g)]
      ring
    · rw [if_neg g, max_eq_right (neg_nonneg.mpr (le_of_not_ge g))]
      nlinarith
  · have h' := le_of_not_ge h
    rw [if_neg h, max_eq_left h', max_eq_right (neg_nonneg.mpr h')]
    by_cases g : 0 ≤ u
    · rw [if_pos g, max_eq_right g]
      nlinarith
    · rw [if_neg g, max_eq_left (le_of_not_ge g)]
      ring

/-- The affine slack of the proposed sum, split into three parts. -/
theorem gridSlack {I : Type*} [Fintype I] (w v x : I → ℝ) (h K L p : ℝ) :
    K + L * ∑ i, (w i)^2 -
        ((∑ i, w i*(x i + 2*L*v i)) + (K-L*(∑ i, (v i)^2)-h)*p)
      = (h - ∑ i, v i*x i) + (K-L*(∑ i, (v i)^2)-h)*(1-p)
        + ∑ i, (L*(w i-v i)^2 - x i*(w i-v i)) := by
  have aux : (∑ i, (L*(w i-v i)^2 - x i*(w i-v i))) =
      L*(∑ i, (w i)^2) + L*(∑ i, (v i)^2) + (∑ i, v i*x i) -
      ∑ i, w i*(x i + 2*L*v i) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [aux]
  ring

#print axioms shear
#print axioms swap
#print axioms step
#print axioms gridSlack
end ExceptionalWidth
