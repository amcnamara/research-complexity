import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DenseMixtures

/-- A four-Lipschitz tag follows the smaller key without a strict
comparison, also at a tie. -/
theorem smallerTag (x y a b : ℝ) (lip : |a-b| ≤ 4*|x-y|) :
    min (a + 4*max (x-y) 0) (b + 4*max (y-x) 0) =
      if x ≤ y then a else b := by
  split
  next h =>
    rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h),
        mul_zero, add_zero]
    rw [abs_of_nonpos (sub_nonpos.mpr h)] at lip
    exact min_eq_left (by linarith [(abs_le.mp lip).2])
  next h =>
    have h' := le_of_not_ge h
    rw [max_eq_left (sub_nonneg.mpr h'), max_eq_right (sub_nonpos.mpr h'),
        mul_zero, add_zero]
    rw [abs_of_nonneg (sub_nonneg.mpr h')] at lip
    exact min_eq_right (by linarith [(abs_le.mp lip).1])

/-- If the ordered keys are in bands centered on different integers,
the straight connection is forced. -/
theorem separated (x y i j H a c : ℝ) (hx : |x-i| < 1/4)
    (hy : |y-j| < 1/4) (gap : i+1 ≤ j)
    (wire : |c-a| ≤ 2*H*max (1-2*max (y-x) 0) 0) :
    c = a := by
  have g : 1/2 < y-x := by
    linarith [(abs_lt.mp hx).2, (abs_lt.mp hy).1]
  rw [max_eq_left (by linarith : 0 ≤ y-x),
      max_eq_right (by linarith : 1-2*(y-x) ≤ 0), mul_zero] at wire
  exact sub_eq_zero.mp (abs_nonpos_iff.mp wire)

/-- The distance-to-knot signal controls restoration of the
unscaled key at a positive atom. -/
theorem restoreRight (b h s B u k : ℝ) (hk : 2 ≤ k) (hs : 1 ≤ s)
    (hu : 0 ≤ u) (hB : u ≤ B) (side : h*s ≤ b)
    (positive : |(b-h*s) - k*s| < s) :
    h + min u (B*max (b-h*s) 0) - min u (B*max (h*s-b) 0) = h + u := by
  have h₁ : 1 ≤ b-h*s := by nlinarith [(abs_lt.mp positive).1]
  have h₂ : u ≤ B*(b-h*s) := hB.trans (le_mul_of_one_le_right (hu.trans hB) h₁)
  rw [max_eq_left (sub_nonneg.mpr side), max_eq_right (sub_nonpos.mpr side),
      mul_zero, min_eq_left h₂, min_eq_right hu, sub_zero]

#print axioms smallerTag
#print axioms separated
#print axioms restoreRight

end DenseMixtures
