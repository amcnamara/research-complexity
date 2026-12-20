import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DesignCheck

/-- Precision h^4 for every column and a cubic displacement guarantee. -/
theorem split (x d h C : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ h) (hC : 0 ≤ C)
    (hd : d ≤ h^4) (hs : d ≤ C*x^3) :
    d ≤ (h^2+C*h)*x^2 := by
  rcases le_total x h with he | he
  · have ha := mul_le_mul_of_nonneg_left he (mul_nonneg hC (sq_nonneg x))
    nlinarith [sq_nonneg (h*x)]
  · have h2 : h^2 ≤ x^2 := by nlinarith
    have hb := mul_le_mul_of_nonneg_left h2 (sq_nonneg h)
    nlinarith [mul_nonneg (mul_nonneg hC ha) (sq_nonneg x)]

/-- Variation of a square when both clipped roots lie in the same interval. -/
theorem squareClip (x y u z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h1 : x ≤ u) (h2 : y ≤ u) (h3 : |x-y| ≤ z/2) :
    |x^2-y^2| ≤ u*z := by
  obtain ⟨hl, hr⟩ := abs_le.mp h3
  have hz : 0 ≤ z := by linarith
  have hm := mul_le_mul_of_nonneg_right (add_le_add h1 h2) hz
  apply abs_le.mpr
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right hl (add_nonneg hx hy)]
  · nlinarith [mul_le_mul_of_nonneg_right hr (add_nonneg hx hy)]

end DesignCheck

#print axioms DesignCheck.split
#print axioms DesignCheck.squareClip
