import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace MenuReview

noncomputable def clip (B x : ℝ) := B*x/(B+|x|)
noncomputable def slope (B x : ℝ) := (B/(B+|x|))^2

theorem cross (x y : ℝ) (h : x ≤ y) :
    0 ≤ y*|x|-x*|y| ∧ y*|x|-x*|y| ≤ (y-x)^2 := by
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx, abs_of_nonneg (hx.trans h)]
    constructor <;> linarith only [sq_nonneg (y-x)]
  rcases le_total 0 y with hy | hy
  · rw [abs_of_nonpos hx, abs_of_nonneg hy]
    constructor <;> linarith only [mul_nonpos_of_nonpos_of_nonneg hx hy,
      sq_nonneg x, sq_nonneg y]
  rw [abs_of_nonpos hx, abs_of_nonpos hy]
  constructor <;> linarith only [sq_nonneg (y-x)]

/-- An exact secant bound, valid across zero and far out on the tails. -/
theorem gain (B x y : ℝ) (hb : 0 < B) (h : x ≤ y) :
    (y-x)*B*slope B x ≤ (B+(y-x))*(clip B y-clip B x) := by
  have hx : 0 < B+|x| := by positivity
  have hy : 0 < B+|y| := by positivity
  have hd := sub_nonneg.mpr h
  have e : 0 ≤ (B+(y-x))*(B+|x|)-B*(B+|y|) := by
    have a := abs_add_le x (y-x)
    rw [add_sub_cancel, abs_of_nonneg hd] at a
    linarith only [mul_le_mul_of_nonneg_left a hb.le, mul_nonneg hd (abs_nonneg x)]
  have a := mul_nonneg (mul_nonneg (mul_nonneg hb.le hb.le) hd) e
  have b := mul_nonneg (mul_nonneg (mul_nonneg hb.le (add_nonneg hb.le hd)) hx.le)
    (cross x y h).1
  unfold clip slope
  field_simp
  rw [div_le_div_iff₀ (pow_pos hx 2) (mul_pos hy hx)]
  linarith only [mul_nonneg hx.le (add_nonneg a b)]

#print axioms MenuReview.cross
#print axioms MenuReview.gain
end MenuReview
