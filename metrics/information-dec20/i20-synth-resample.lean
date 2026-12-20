import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BranchSample

/-- A retained sublaw r ≤ actual. Its mean m lies below the target t.
The positive deviation of m−r is charged once. -/
theorem retain (t m r actual : ℝ) (ht : m ≤ t) (hr : r ≤ actual) :
    min t actual ≥ m - max (m-r) 0 := by
  apply le_min
  · linarith [le_max_right (m-r) (0:ℝ)]
  · linarith [le_max_left (m-r) (0:ℝ)]

/-- A small erased set can be paid for by increasing the success
probability on its complement by twice the erased fraction. -/
theorem absorb (q p : ℝ) (hq : 0 ≤ q) (h : q+2*p ≤ 1) (hp : 0 ≤ p) :
    q^2 ≤ (1-2*p)*(q+2*p)^2 := by
  have hv : 0 ≤ q+2*p := by linarith
  have h1 := mul_le_mul_of_nonneg_right h hv
  linarith only [mul_le_mul_of_nonneg_right h1 hp, mul_nonneg hq hp]

/-- With at most four supported tag pairs per original channel, all
unsupported successes must be paid by guesses. -/
theorem tags (common hits guesses k cells alphabet : ℝ)
    (hs : common ≤ hits + guesses) (hc : 0 < cells) (ha : 0 < alphabet)
    (hh : hits*cells ≤ 4*k) (hg : guesses*alphabet ≤ 2) :
    1 - 4*k/cells - 2/alphabet ≤ 1 - common := by
  linarith [ (le_div_iff₀ hc).2 hh, (le_div_iff₀ ha).2 hg ]

#print axioms retain
#print axioms absorb
#print axioms tags
end BranchSample
