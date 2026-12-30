import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedReassignment
open Finset

/-- Normalize the second row beforehand. Native prices may vanish. -/
theorem split (x y : ℝ) : |x-y| + 2 * min x y = x+y := by
  rcases le_total x y with h | h
  · rw [min_eq_left h, abs_of_nonpos (sub_nonpos.mpr h)]
    ring
  · rw [min_eq_right h, abs_of_nonneg (sub_nonneg.mpr h)]
    ring

/-- The two budgets are spent exactly once on a fixed mixed vector. -/
theorem budgets {ι : Type} [Fintype ι] (f g u : ι → ℝ) (a b : ℝ)
    (hf : ∑ s, f s * |u s| = |a|) (hg : ∑ s, g s * |u s| = |b|) :
    (∑ s, |f s - g s| * |u s|) + 2 * (∑ s, min (f s) (g s) * |u s|) = |a| + |b| := by
  rw [← hf, ← hg, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rw [← mul_assoc, ← add_mul, split, add_mul]

/-- Two normalized means determine both interval endpoints stably. -/
theorem endpoints (p L M x y e : ℝ)
    (hp : 0 < p) (hl : p ≤ L + M) (he : 0 ≤ e)
    (hm : |x-y| ≤ 2*p*e) (hv : |L^2-M^2| ≤ 36*p^2*e) :
    |(x+L)/2 - (y+M)/2| ≤ 19*p*e ∧ |(x-L)/2 - (y-M)/2| ≤ 19*p*e := by
  have hd : |L-M| ≤ 36*p*e := by
    apply le_of_mul_le_mul_right _ (show 0 < L + M by linarith)
    calc
      |L - M| * (L + M) = |L^2-M^2| := by
        rw [sq_sub_sq, abs_mul, abs_of_pos (show 0 < L + M by linarith), mul_comm]
      _ ≤ 36*p^2*e := hv
      _ = 36*p*e*p := by ring
      _ ≤ 36*p*e*(L+M) := mul_le_mul_of_nonneg_left hl
          (mul_nonneg (mul_nonneg (by norm_num) hp.le) he)
  rw [abs_le] at hm hd
  constructor <;> rw [abs_le] <;> constructor <;> linarith

/-- The scalar coefficient attached to one dense column in the fractional control. -/
theorem redistribute (a mean η : ℝ) (h : η < 1) :
    (1-η) * ((a-η*mean)/(1-η)) + η*mean = a := by
  rw [mul_div_cancel₀ _ (sub_ne_zero.mpr h.ne')]
  ring

end MixedReassignment

#print axioms MixedReassignment.split
#print axioms MixedReassignment.budgets
#print axioms MixedReassignment.endpoints
#print axioms MixedReassignment.redistribute
