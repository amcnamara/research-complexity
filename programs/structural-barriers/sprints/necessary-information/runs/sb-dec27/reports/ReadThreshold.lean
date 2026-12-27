import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Point charge, storage costs, and the surplus in both coverage probabilities.
The conditional estimate for joint membership and the list construction are by hand. -/
namespace ReadThreshold

-- Use when 2 ≤ j ≤ r - 1 and the vertical also succeeds.
theorem partialCharge (r j w : ℝ) (hj : 2 ≤ j) (hr : j ≤ r - 1)
    (hw : j*w = 2*j - 1) : j + (r-1) ≤ 1 + (r-1)*w := by
  have h := mul_nonneg (show 0 ≤ r-1-j by linarith) (show 0 ≤ j-1 by linarith)
  have h' := congrArg (fun z : ℝ => (r-1)*z) hw
  dsimp at h'
  apply le_of_mul_le_mul_left _ (show 0 < j by linarith)
  nlinarith only [h,h']

theorem verticalSlack (x t g : ℝ) (hx : 0 < x) (hg : 0 < g)
    (base : x*(1-t) = 1/3)
    (u : ℝ) (hu : u*(1-t) = x*g/2) (pos : 0 ≤ u) :
    (x+u)*(1-t-g) < 1/3 := by
  nlinarith [mul_pos hx hg, mul_nonneg pos hg.le]

theorem horizontalSlack (x t g u z : ℝ) (hx : 0 < x) (hg : 0 < g)
    (hu : u*(1-t) = x*g/2) (hz : (1-x)*z = x/4)
    (pos : 0 ≤ u) (c : 0 ≤ z) :
    (1-x-u)*(1-t+z*g) < (1-x)*(1-t) := by
  have eq := congrArg (fun a : ℝ => a*g) hz
  dsimp at eq
  nlinarith only [hu, eq, mul_pos hx hg, mul_nonneg (mul_nonneg pos c) hg.le]

theorem costA (a L g y gain : ℝ) (base : a*L = 1) (ha : a+g ≤ 2)
    (hl : L ≤ 1) (hg : 0 < g) (hy : 0 ≤ y) (small : y ≤ g)
    (saving : 4*g ≤ gain) : (a+g)*(L+y/4)-gain < 1 := by
  nlinarith only [base, saving, small, hg, mul_le_mul_of_nonneg_left hl hg.le,
    mul_le_mul_of_nonneg_right ha hy]

theorem costB (a L y : ℝ) (base : a*L = 1) (ha : a ≤ 2)
    (hl : 3/4 ≤ L) (hy : 0 < y) : (a-y)*(L+y/4) < 1 := by
  nlinarith only [base, hy, sq_nonneg y, mul_le_mul_of_nonneg_left hl hy.le,
    mul_le_mul_of_nonneg_right ha hy.le]

end ReadThreshold
#print axioms ReadThreshold.partialCharge
#print axioms ReadThreshold.verticalSlack
#print axioms ReadThreshold.horizontalSlack
#print axioms ReadThreshold.costA
#print axioms ReadThreshold.costB
