import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.FieldSimp

namespace CommonPayment

/-- A noncentral index loses strictly even after the full tangent step. -/
theorem strict_loss (M L : ℝ) (hL : 0 < L) (hM : 2*L < M)
    (d : ℤ) (hd : d ≠ 0) : 0 < M * (d:ℝ)^2 - 2 * L * (d:ℝ) := by
  have h : (d:ℝ) ≤ (d:ℝ)^2 := by
    have a : d ≤ d^2 := by
      rcases lt_or_gt_of_ne hd with lt | gt
      · exact le_trans lt.le (sq_nonneg d)
      · have h1 : 1 ≤ d := by omega
        nlinarith
    exact_mod_cast a
  have ne : (d:ℝ) ≠ 0 := by exact_mod_cast hd
  nlinarith only [mul_pos (sub_pos.mpr hM) (sq_pos_of_ne_zero ne),
    mul_nonneg hL.le (sub_nonneg.mpr h)]

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem own_column (x y z q : V) (s L : ℝ) (hs : 0 < s) (hL : 0 < L) :
    y + q + ((1-s/L) • z + (s/L) • (z + (L/s) • (x-y))) = x + (q+z) := by
  have a : s/L * (L/s) = 1 := by field_simp
  rw [smul_add, smul_smul, a, one_smul]
  module

theorem certificate (a b h L t : ℝ) :
    ((1-t)*h-a) + (t*(h-L)-b) + L*t = h-(a+b) := by ring

#print axioms strict_loss
#print axioms own_column
#print axioms certificate
end CommonPayment
