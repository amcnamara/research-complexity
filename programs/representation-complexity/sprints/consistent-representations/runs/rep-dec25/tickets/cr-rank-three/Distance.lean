import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Folding, interpolation and the local rank-three cone obstruction. -/
namespace FoldedDistance

theorem reflection (x y : ℝ) :
    (x-y)^2 = (|x|-|y|)^2 +
      4 * (max x 0 * max (-y) 0 + max (-x) 0 * max y 0) := by
  rcases le_total 0 x with hx|hx <;> rcases le_total 0 y with hy|hy
  · rw [abs_of_nonneg hx, abs_of_nonneg hy, max_eq_right (neg_nonpos.mpr hx),
        max_eq_right (neg_nonpos.mpr hy)]
    ring
  · rw [abs_of_nonneg hx, abs_of_nonpos hy, max_eq_left hx, max_eq_right hy,
        max_eq_left (neg_nonneg.mpr hy)]
    ring
  · rw [abs_of_nonpos hx, abs_of_nonneg hy, max_eq_right hx, max_eq_left hy,
        max_eq_left (neg_nonneg.mpr hx)]
    ring
  · rw [abs_of_nonpos hx, abs_of_nonpos hy, max_eq_right hx, max_eq_right hy]
    ring

/-- The kernel increment is affine in the second variable on a slope-one
or slope-minus-one segment of a sequence of folds. -/
theorem interpolate (x u a b t slope intercept : ℝ) (hs : slope^2 = 1) :
    (x-((1-t)*a+t*b))^2 - (u-(slope*((1-t)*a+t*b)+intercept))^2 =
      (1-t)*((x-a)^2 - (u-(slope*a+intercept))^2) +
      t*((x-b)^2 - (u-(slope*b+intercept))^2) := by
  linear_combination (t-t^2)*(a^2-2*a*b+b^2)*hs

theorem witness {ι : Type} [Fintype ι] (w value lead : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hv : ∀ i, 0 ≤ value i)
    (diff : (∑ i, w i * value i) < ∑ i, w i * lead i) :
    ∃ i, 0 < lead i ∧ value i < lead i := by
  by_contra hn
  apply (not_le.mpr diff)
  apply Finset.sum_le_sum
  intro i _
  apply mul_le_mul_of_nonneg_left _ (hw i)
  by_contra! h
  exact hn ⟨i, lt_of_le_of_lt (hv i) h, h⟩

/-- One nonnegative generator can certify at most two adjacent nodes. -/
theorem no_skip (a b c l m n : ℝ) (hab : 1 ≤ b-a) (hbc : 1 ≤ c-b)
    (hl : 0 ≤ l) (ha : l*a^2+m*a+n < l) (hc : l*c^2+m*c+n < l) :
    l*b^2+m*b+n < 0 := by
  have hprod := mul_le_mul_of_nonneg_right
    (one_le_mul_of_one_le_of_one_le hab hbc) hl
  have hm : 0 < c-a := by linarith
  have he : (c-b)*(l*a^2+m*a+n) + (b-a)*(l*c^2+m*c+n) =
      (c-a)*((l*b^2+m*b+n)+(b-a)*(c-b)*l) := by ring
  have hlt : (l*b^2+m*b+n)+(b-a)*(c-b)*l < l := by
    apply lt_of_mul_lt_mul_left _ hm.le
    rw [← he]
    linarith only [mul_lt_mul_of_pos_left ha (show 0 < c-b by linarith),
      mul_lt_mul_of_pos_left hc (show 0 < b-a by linarith)]
  linarith

#print axioms reflection
#print axioms interpolate
#print axioms witness
#print axioms no_skip
end FoldedDistance
