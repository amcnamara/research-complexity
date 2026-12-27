import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SharingCheck
open Real

/-- N is the length, g counts gates and e counts excess occurrences.
    b bounds placements on the compressed graph. The comparison between
    the two partition estimates supplies gap. The cutoffs are eventually
    true for the same positive constant c. -/
theorem invert {N g e b C c : ℝ}
    (length : 2 ≤ N) (gates : 1 ≤ g) (free : 0 ≤ e) (wires : e ≤ 2*g)
    (constant : 1 ≤ C) (positive : 0 < c) (small : c ≤ 1)
    (gap : 32*C*c*N ≤ 2*b + logb 2 (g+1))
    (budget : b*logb 2 (e+2) ≤ C*(e+1))
    (cutoff : 2*logb 2 N ≤ c*N) (scaleCut : N ≤ (8*c*N)^2) :
    c*N*logb 2 N ≤ g ∧ ((2:ℝ)^(c*N) ≤ g ∨ c*N*logb 2 N ≤ e) := by
  have two : (1:ℝ) < 2 := by norm_num
  have cn : 0 < C := by linarith
  have nn : 0 < N := by linarith
  have gn : 0 < g := by linarith
  have logN : 1 ≤ logb 2 N := by
    simpa only [logb_self_eq_one two] using
      logb_le_logb_of_le two (by norm_num : (0:ℝ) < 2) length
  have large : 2 ≤ c*N := by linarith
  have cost : c*N ≤ C*c*N := by
    have := mul_le_mul_of_nonneg_right constant (mul_pos positive nn).le
    linarith only [this]
  by_cases cheap : b < 8*C*c*N
  · have logg : logb 2 (g+1) ≤ 1 + logb 2 g := by
      have h := logb_le_logb_of_le two (show 0 < g+1 by linarith)
        (show g+1 ≤ 2*g by linarith)
      rwa [logb_mul (by norm_num) gn.ne', logb_self_eq_one two] at h
    have high : c*N ≤ logb 2 g := by linarith only [gap,cheap,logg,large,cost]
    have pow : (2:ℝ)^(c*N) ≤ g := (le_logb_iff_rpow_le two gn).mp high
    have square : N^2 ≤ g := by
      apply (logb_le_logb two (by positivity) gn).mp
      rw [logb_pow]
      norm_num
      linarith only [cutoff,high]
    have less : c*N ≤ N := by nlinarith
    have price : logb 2 N ≤ N := by linarith
    have area := mul_le_mul less price (by linarith) nn.le
    exact ⟨area.trans (by nlinarith only [square]),Or.inl pow⟩
  · have bmin := le_of_not_gt cheap
    have logE : 1 ≤ logb 2 (e+2) := by
      simpa only [logb_self_eq_one two] using
        logb_le_logb_of_le two (by norm_num : (0:ℝ) < 2) (show 2 ≤ e+2 by linarith)
    have bn : 0 ≤ b := by linarith only [large,cost,bmin]
    have e0 : 8*c*N ≤ e+1 := by
      apply le_of_mul_le_mul_left _ cn
      have h := mul_le_mul_of_nonneg_left logE bn
      linarith only [h,bmin,budget]
    have scale : N ≤ (e+2)^2 := by
      exact scaleCut.trans (pow_le_pow_left₀ (by positivity) (by linarith only [e0]) 2)
    have twice : logb 2 N ≤ 2 * logb 2 (e+2) := by
      have h := logb_le_logb_of_le two nn scale
      rw [logb_pow] at h
      norm_num at h
      exact h
    have e1 : 4*c*N*logb 2 N ≤ e+1 := by
      apply le_of_mul_le_mul_left _ cn
      have h := mul_le_mul_of_nonneg_left twice (by positivity : 0 ≤ 4*C*c*N)
      have l := mul_le_mul_of_nonneg_right bmin (by linarith : 0 ≤ logb 2 (e+2))
      linarith only [h,l,budget]
    have paid : 2*c*N*logb 2 N ≤ e := by linarith only [e0,e1,large]
    constructor
    · linarith only [paid,wires]
    · exact Or.inr (by linarith only [paid,free])

#print axioms SharingCheck.invert
end SharingCheck
