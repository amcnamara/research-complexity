import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeakMarker

/-- The sign-mixture likelihood ratio after normalization by both marginals. -/
theorem mix (a b : ℝ) :
    ((1+a)*(1+b) + (1-a)*(1-b))/2 = 1 + a*b := by ring

/-- The posterior after concatenating two sign strings is bounded by
the sum of the absolute posterior bounds. -/
theorem join (a b A B : ℝ) (ha : -A ≤ a) (ha' : a ≤ A)
    (hb : -B ≤ b) (hb' : b ≤ B) (h : A+B ≤ 1) :
    -(A+B)*(1+a*b) ≤ a+b ∧ a+b ≤ (A+B)*(1+a*b) := by
  have pa : 0 ≤ A := by linarith
  have pb : 0 ≤ B := by linarith
  by_cases h' : 0 ≤ a*b
  · have m := mul_nonneg (add_nonneg pa pb) h'
    constructor <;> linarith
  · have m := mul_le_mul_of_nonpos_right h (le_of_not_ge h')
    rcases le_total 0 a with h0|h0
    · have hb0 : b ≤ 0 := le_of_not_gt fun h1 => h' (mul_nonneg h0 h1.le)
      have l := mul_nonneg h0 (show 0 ≤ 1+b by linarith)
      have t := mul_nonneg (neg_nonneg.mpr hb0) (show 0 ≤ 1-a by linarith)
      constructor <;> linarith
    · have hb0 : 0 ≤ b := le_of_not_gt fun h1 => h' (mul_nonneg_of_nonpos_of_nonpos h0 h1.le)
      have l := mul_nonneg hb0 (show 0 ≤ 1+a by linarith)
      have t := mul_nonneg (neg_nonneg.mpr h0) (show 0 ≤ 1-b by linarith)
      constructor <;> linarith

#print axioms mix
#print axioms join
end WeakMarker
