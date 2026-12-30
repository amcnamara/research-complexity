import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedMaskSavings

/-- Capacity one per slot, normalized by W N / 8. -/
theorem badBudget (n bad demand δ : ℝ) (positive : 0 < δ)
    (charged : demand ≤ n - δ*bad)
    (small : n ≤ demand + δ^4 * demand / 2) :
    bad ≤ δ^3 * demand / 2 := by
  apply le_of_mul_le_mul_left _ positive
  linarith

/-- Saturation forces the normalized atom mean at one represented label.
a is the inverse of the ideal support probability and t the label count. -/
theorem mean (t a μ δ : ℝ)
    (ht : t ≤ 2) (ha : a ≤ 16) (hm : 0 ≤ μ) (hd : 0 ≤ δ)
    (part : 1 - t*δ ≤ a*μ) :
    1 - 2*δ ≤ 16*μ := by
  linarith [mul_le_mul_of_nonneg_right ht hd, mul_le_mul_of_nonneg_right ha hm]

theorem ratio (μ δ norm : ℝ)
    (hm : 0 ≤ μ) (hd : δ ≤ 1/32)
    (lower : 1 - 2*δ ≤ 16*μ) (upper : norm^2 ≤ μ) :
    (1-2*δ)*norm^2 ≤ 16*μ^2 := by
  have hn : 0 ≤ 1-2*δ := by linarith
  linarith [mul_le_mul_of_nonneg_right lower hm, mul_le_mul_of_nonneg_left upper hn]

theorem threshold (δ : ℝ) (hd : 0 ≤ δ) (small : δ ≤ 1/32) :
    1 ≤ (1+2*δ)^2*(1-2*δ) := by
  have h : 0 ≤ 1 - 2*δ - 4*δ^2 := by
    nlinarith [mul_nonneg hd (show 0 ≤ 1/32-δ by linarith)]
  linarith [mul_nonneg hd h]

theorem norm (δ fraction rate literal : ℝ)
    (hd : 0 ≤ δ) (low : 10*δ ≤ fraction) (high : fraction ≤ 1)
    (factor : rate ≤ 1+2*δ) (lits : literal ≤ δ) :
    (1-fraction)*rate + δ + fraction/2 + literal ≤ 1 := by
  have hp : 0 ≤ fraction := by linarith
  linarith [mul_le_mul_of_nonneg_left factor (sub_nonneg.mpr high), mul_nonneg hp hd]

theorem labels (p δ d first second mass : ℝ) (hd : 0 < δ*d)
    (total : first + mass/(δ*d) ≤ 5*δ*p)
    (large : second*(δ*d) ≤ mass) : first+second ≤ 5*δ*p := by
  linarith [(le_div_iff₀ hd).mpr large]

/-- The provisional loss keeps a positive coefficient when corrected. -/
theorem corrected (L old rem positive β : ℝ)
    (center : L = rem + positive/2) :
    L = β*old+(1-β)*rem+((1-β)*positive/2+β*(L-old)) := by
  rw [center]
  ring

#print axioms badBudget
#print axioms mean
#print axioms ratio
#print axioms threshold
#print axioms norm
#print axioms labels
#print axioms corrected
end MixedMaskSavings
