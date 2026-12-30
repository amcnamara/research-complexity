import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SurvivingJumps

/-- A linear reading taking only two values cannot see parallel
    pairs of gradients of two different positive lengths. -/
theorem invisible (a b p q r s t x : ℝ)
    (hp : p = a ∨ p = b) (hq : q = a ∨ q = b)
    (hr : r = a ∨ r = b) (hs : s = a ∨ s = b)
    (ht : 0 < t) (h : p-q = (t+1)*x) (k : r-s = t*x) : x = 0 := by
  rcases lt_trichotomy x 0 with hx|hx|hx
  · have h1 := mul_neg_of_pos_of_neg ht hx
    rcases hp with hp|hp <;> rcases hq with hq|hq <;>
      rcases hr with hr|hr <;> rcases hs with hs|hs <;> linarith
  · exact hx
  · have h1 := mul_pos ht hx
    rcases hp with hp|hp <;> rcases hq with hq|hq <;>
      rcases hr with hr|hr <;> rcases hs with hs|hs <;> linarith

/-- The output on one fibre has a genuine hinge at u.
    Its representation by one nonconstant comparison must tie there. -/
theorem threshold (a b c t e u v : ℝ) (ht : 0 < t)
    (f : ∀ y : ℝ, a + b*y + c * max 0 (t*(y-v)) = e + max u y) :
    v = u := by
  rcases lt_trichotomy v u with h|h|h
  · obtain ⟨w, hw, hw'⟩ := exists_between h
    have fa := f w
    have fb := f u
    have fc := f (u+(u-w))
    rw [max_eq_right (mul_nonneg ht.le (sub_nonneg.mpr hw.le)), max_eq_left hw'.le] at fa
    rw [max_eq_right (mul_nonneg ht.le (sub_nonneg.mpr h.le)), max_self] at fb
    rw [max_eq_right (mul_nonneg ht.le (sub_nonneg.mpr (by linarith))), max_eq_right (by linarith : u ≤ u+(u-w))] at fc
    linarith
  · exact h
  · obtain ⟨w, hw, hw'⟩ := exists_between h
    have fa := f w
    have fb := f u
    have fc := f (u-(w-u))
    rw [max_eq_left (mul_nonpos_of_nonneg_of_nonpos ht.le (sub_nonpos.mpr hw'.le)), max_eq_right hw.le] at fa
    rw [max_eq_left (mul_nonpos_of_nonneg_of_nonpos ht.le (sub_nonpos.mpr h.le)), max_self] at fb
    rw [max_eq_left (mul_nonpos_of_nonneg_of_nonpos ht.le (sub_nonpos.mpr (by linarith))), max_eq_left (by linarith : u-(w-u) ≤ u)] at fc
    linarith

/-- The first record can cancel all but one unit of the base jump. -/
theorem residual (g y n : ℝ) (hy : g < y) :
    (n+1)*g + n * max 0 (y-g) = g + n*y := by
  rw [max_eq_right (sub_nonneg.mpr hy.le)]
  ring

#print axioms invisible
#print axioms threshold
#print axioms residual

end SurvivingJumps
