import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EntropyBoundary

theorem balancedPrefix (m : ℕ) (hm : 2 ≤ m) :
    m ≤ 3*((m+2)/3) ∧ 2*((m+2)/3) ≤ m := by omega

/-- Charge the boundary only once, then pay for the reports in the split
components and the remaining directed influences. -/
theorem separate (whole after part kept boundary touched deleted : ℝ)
    (reveal : whole - after ≤ boundary) (subadd : after ≤ part)
    (loss : part - kept ≤ touched + deleted) :
    whole - kept ≤ boundary + touched + deleted := by linarith

/-- Weighted pooled shift on a split incidence with nonzero posterior bias. -/
theorem pooled (w t d : ℝ) :
    (w-2*t*d)/3 + 2*(w-t*d)/3 = w - 4*t*d/3 := by ring

/-- The linear loss for every equal-block refinement, from the measured
per-incidence gap and number of edges crossing a balanced prefix. -/
theorem gap (n full cut g s kept : ℝ)
    (hn : 0 < n) (he : n/64 ≤ cut)
    (hc : kept ≤ 2*full*g + 2*cut*s)
    (hs : 48/10000 < g-s) :
    15*n/100000 < 2*(full+cut)*g-kept := by
  have hcut : 0 < cut := by linarith
  have hgain := mul_lt_mul_of_pos_left hs hcut
  linarith

#print axioms balancedPrefix
#print axioms separate
#print axioms pooled
#print axioms gap
end EntropyBoundary
