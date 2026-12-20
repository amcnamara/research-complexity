import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ClipCheck

/-- If x already survived clipping the component pays nothing.
Otherwise the overlap credit of the label is at most the clipped
credit plus the retained label weight times its lost fraction. -/
theorem charge (p x w B : ℝ) (hp : 0 ≤ p) (hx : 0 ≤ x)
    (hw : 0 ≤ w) (hb : 0 ≤ B) :
    min p (w*x) ≤ w * min x (B*p) + w*x*max (1-B*w) 0 := by
  rcases le_total x (B*p) with h|h
  · rw [min_eq_left h]
    exact (min_le_right _ _).trans (le_add_of_nonneg_right
      (mul_nonneg (mul_nonneg hw hx) (le_max_right _ _)))
  · rw [min_eq_right h]
    rcases le_total (1-B*w) 0 with t|t
    · rw [max_eq_right t]
      linarith [min_le_left p (w*x), mul_nonpos_of_nonpos_of_nonneg t hp]
    · rw [max_eq_left t]
      rcases le_total p (w*x) with e|e
      · rw [min_eq_left e]
        linarith [mul_nonneg (sub_nonneg.mpr e) t]
      · rw [min_eq_right e]
        linarith [mul_nonneg (sub_nonneg.mpr e) (mul_nonneg hb hw)]

theorem price (w B : ℝ) :
    4*B*(w*max (1-B*w) 0) ≤ 1 := by
  rcases le_total (1-B*w) 0 with h|h
  · rw [max_eq_right h]; simp
  · rw [max_eq_left h]
    linarith [sq_nonneg (1-2*B*w)]

/-- Missing mass after covering at most k singled-out cells. -/
theorem jump (s k N d : ℝ) (hd : 0 < d) (hk : 2*k < N)
    (h : s ≤ 1/2 - (N-k)*d + k*d) : s < 1/2 := by
  linarith [mul_lt_mul_of_pos_right hk hd]

#print axioms charge
#print axioms price
#print axioms jump
end ClipCheck
