import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlankMenu

/-- A decoded short class never exceeds one unit of off-request payload. -/
theorem marked (d : ℝ) (hd : 0 ≤ d) :
    (1+d)*(1-2*d) ≤ 1 := by nlinarith

/-- x is requested short mass divided by nonrequest mass. -/
theorem needed (x g d : ℝ) (hx : 0 ≤ x) (hg : g ≤ 1) (hd : 0 ≤ d)
    (ho : 1 < -2*x + g*(1+d)) : x < d ∧ 1-d < g := by
  constructor
  · nlinarith [mul_nonneg hd (sub_nonneg.mpr hg)]
  · by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1+d by linarith)]

/-- The posterior proposal pays at most three times off-request mass. -/
theorem layer (x g d l : ℝ) (hd : 0 < d) (hu : d ≤ 1)
    (hl : 0 ≤ l) (ht : d*d*l = 1) (hx : x < d) (hg : 1-d < g) :
    x + (1-g)*2*d*l ≤ 3 := by
  have h := mul_le_mul_of_nonneg_right (show 1-g ≤ d by linarith)
      (mul_nonneg hd.le hl)
  linarith

/-- Hypothetical payload error forced by the forward cap. -/
theorem miss (b d : ℝ) (hb : 0 ≤ b) (hd : 0 < d) (hu : d ≤ 1/4)
    (hf : (1-d/2)*(1+d)*(1-b) ≤ 1+d/16) : d/8 ≤ b := by
  have lo : 1+3*d/8 ≤ (1-d/2)*(1+d) := by
    nlinarith [mul_nonneg hd.le (sub_nonneg.mpr hu)]
  have hi : (1-d/2)*(1+d) ≤ 2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right hi hb]

/-- KL at the earlier long class, cleared by the later scale d. -/
theorem binary (b d l : ℝ) (hd : 0 < d) (hu : d ≤ 1/64)
    (ht : d*d*l = 1) (hl : 1 ≤ l) (hm : d/8 ≤ b) :
    1 ≤ 16*d*(b*(l-1)-1) := by
  have h := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right hm (sub_nonneg.mpr hl)) hd.le
  nlinarith [mul_nonneg hd.le (sub_nonneg.mpr hu)]

/-- w is off-request long mass relative to eta, z is the conditional KL. -/
theorem incompatible (m d w z : ℝ) (hm : 2 ≤ m) (hd : 0 < d)
    (hw : 1024*(m+1)*d ≤ 4*w) (hz : 1 ≤ 16*d*z) :
    4*m+3 < w*z := by
  have hp : 0 ≤ z := by
    by_contra! h
    nlinarith [mul_neg_of_pos_of_neg hd h]
  linarith [mul_le_mul_of_nonneg_right hw hp,
    mul_le_mul_of_nonneg_left hz (show 0 ≤ m+1 by linarith)]

#print axioms marked
#print axioms needed
#print axioms layer
#print axioms miss
#print axioms binary
#print axioms incompatible
end BlankMenu
