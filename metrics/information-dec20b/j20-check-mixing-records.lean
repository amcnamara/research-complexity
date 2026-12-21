import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NoisyRuns

theorem scaled (c r : ℝ) (hc : 0 < c) (hr : c ≤ r) :
    |c/r| ≤ 1 := by
  have hp := hc.trans_le hr
  rw [abs_of_pos (div_pos hc hp)]
  exact (div_le_one hp).mpr hr

/-- Telescoping normalized reciprocal factors costs at most one
copy of the predictor gap divided by the floor per factor. -/
theorem step (c r s x y : ℝ) (hc : 0 < c) (hr : c ≤ r) (hs : c ≤ s)
    (hy : |y| ≤ 1) :
    |c/r*x - c/s*y| ≤ |x-y| + |s-r|/c := by
  have rp := hc.trans_le hr
  have sp := hc.trans_le hs
  have id : c/r*x - c/s*y = c/r*(x-y) + (c/s*y)*((s-r)/r) := by
    field_simp
    ring
  rw [id]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (scaled c r hc hr)
  · rw [abs_mul, abs_mul, abs_div (s-r) r, abs_of_pos rp]
    have b := mul_le_one₀ (scaled c s hc hs) (abs_nonneg y) hy
    exact (mul_le_of_le_one_left (div_nonneg (abs_nonneg _) rp.le) b).trans
      (div_le_div_of_nonneg_left (abs_nonneg _) hc hr)

theorem absorb (gap direct coeff : ℝ) (hg : 0 ≤ gap) (hc : coeff ≤ 1/2)
    (h : gap ≤ direct + coeff*gap) : gap ≤ 2*direct := by
  linarith [mul_le_mul_of_nonneg_right hc hg]

theorem exponent (r k : ℕ) (hr : 3 ≤ r) (hk : k = 2*(r-1)-1) :
    2*k+1 = 4*r-5 := by omega

#print axioms scaled
#print axioms step
#print axioms absorb
#print axioms exponent
end NoisyRuns
