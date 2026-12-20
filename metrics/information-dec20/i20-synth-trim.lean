import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TrimDensity

/-- Row scaling by the square root of a marginal ratio.
p is the scaled square times the old marginal m. -/
theorem scaling (p m a : ℝ) (hm : 0 ≤ m) (ha : 0 ≤ a)
    (h : p = a^2*m) : 2*p*(1-a) ≤ m-p := by
  have h1 : 0 ≤ (1-a)^2 * (1+2*a) := mul_nonneg (sq_nonneg _) (by linarith)
  rw [h]
  linarith only [mul_nonneg h1 hm]

theorem entry (p f a b : ℝ) (hp : 0 ≤ p) (hl : 0 ≤ a) (hu : a ≤ 1)
    (hb : 0 ≤ b) (hv : b ≤ 1) :
    p-min p (a*b*f) ≤ max (p-f) 0 + p*(1-a)+p*(1-b) := by
  have hpos := mul_nonneg hl hb
  have hprod : a*b ≤ 1 := by nlinarith
  have hsum := mul_nonneg hp (mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hv))
  have hmax := mul_le_mul_of_nonneg_left (le_max_left (p-f) (0:ℝ)) hpos
  have hbound := mul_le_mul_of_nonneg_right hprod (le_max_right (p-f) (0:ℝ))
  have h0 := le_max_right (p-f) (0:ℝ)
  rcases le_total p (a*b*f) with h | h
  · rw [min_eq_left h]
    nlinarith
  rw [min_eq_right h]
  linarith

/-- An upper cap of one on the log score preserves the tangent bound. -/
theorem upperScore (v q h : ℝ) (hq : 0 ≤ q)
    (ht : v-q ≤ v*h) : v-q ≤ v*min 1 h := by
  rcases le_total h 1 with hu | hu
  · rwa [min_eq_right hu]
  rw [min_eq_left hu]
  linarith

#print axioms scaling
#print axioms entry
#print axioms upperScore
end TrimDensity
