import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedCross
open Finset

/-- Large entries of a rank-one nonnegative summand generate an entire
rectangle of entries strictly above the possible defect on zeros. -/
theorem cross (x y u v η cap t : ℝ)
    (hx : t ≤ x) (hy : t ≤ y) (hu : 0 ≤ u) (hv : v ≤ cap)
    (ht : 0 ≤ t) (hc : 0 ≤ cap)
    (eq : x*y = u*v) (h : η*cap < t^2) : η < u := by
  by_contra! bad
  have hxy := mul_le_mul hx hy ht (ht.trans hx)
  have huv := mul_le_mul_of_nonneg_left hv hu
  have huc := mul_le_mul_of_nonneg_right bad hc
  nlinarith only [hxy, huv, huc, eq, h]

/-- Applied with a proposed count strictly smaller than the rectangle bound. -/
theorem large {ι : Type*} (I : Finset ι) (g : ι → ℝ) (t : ℝ)
    (small : (I.card : ℝ)*t < 1) (one : 1 ≤ ∑ i ∈ I, g i) :
    ∃ i ∈ I, t ≤ g i := by
  by_contra! h
  have sub : ∑ i ∈ I, g i ≤ ∑ _i ∈ I, t :=
    sum_le_sum (fun i hi => (h i hi).le)
  rw [sum_const, nsmul_eq_mul] at sub
  exact (not_lt_of_ge (one.trans sub)) small

/-- One sign per position is already enough for the cubic bound. -/
theorem count (p N W Z b : ℝ) (hw : 0 < W) (hz : 0 < Z)
    (cover : N*W*p*Z/4 ≤ b*(W*Z/8)) : 2*p*N ≤ b := by
  apply le_of_mul_le_mul_right _ (show 0 < W*Z/8 by exact div_pos (mul_pos hw hz) (by norm_num))
  linarith only [cover]

#print axioms cross
#print axioms large
#print axioms count
end MixedCross
