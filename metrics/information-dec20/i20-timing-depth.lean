import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseDepth

/-- After the next item, r further observations are sampled
    out of n remaining ones. Compare two possible next values. -/
theorem reveal (past total x y n r l bound : ℝ) (hn : 0 < n) (hl : 0 < l)
    (hr : 0 ≤ r) (fit : r ≤ n) (hx : x ≤ bound) (hy : 0 ≤ y) (hb : 0 ≤ bound) :
    (past+x+(total-x)*r/n)/l - (past+y+(total-y)*r/n)/l ≤ bound/l := by
  rw [← sub_div, div_le_div_iff_of_pos_right hl]
  field_simp
  rw [div_le_iff₀ hn]
  nlinarith only [mul_nonneg (sub_nonneg.mpr fit)
    (show 0 ≤ bound-x+y by linarith),mul_nonneg hr hb]

/-- Change of conditional law for an increment whose range has width L. -/
theorem drift {ι : Type} [Fintype ι] (p q v : ι → ℝ) (a L : ℝ)
    (hp : ∑ i, p i = 1) (hq : ∑ i, q i = 1)
    (lo : ∀ i, a ≤ v i) (hi : ∀ i, v i ≤ a+L) :
    (∑ i, q i * v i) - (∑ i, p i * v i) ≤ L/2 * ∑ i, |q i-p i| := by
  have zero : ∑ i, (q i-p i)*(a+L/2) = 0 := by
    rw [← Finset.sum_mul,Finset.sum_sub_distrib,hp,hq]; ring
  rw [← Finset.sum_sub_distrib, ← sub_zero (∑ i, (q i*v i - p i*v i)),
      ← zero, ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rcases le_total (p i) (q i) with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (hi i))]
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (lo i))]

#print axioms reveal
#print axioms drift
end SparseDepth
