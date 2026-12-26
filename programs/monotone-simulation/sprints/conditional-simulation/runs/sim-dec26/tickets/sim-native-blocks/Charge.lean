import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace TransverseCharge
open Finset
variable {ι : Type*}

/-- A part meeting many active rows is charged to horizontal cost.
A part meeting few rows is charged to the number of its uses.
In the threshold application the size floor is H². -/
theorem charge (S : Finset ι) (occ size uses rows : ι → ℝ) {H cap : ℝ}
    (nH : 0 < H) (nc : 0 ≤ cap)
    (floorSize : ∀ i ∈ S, H^2 ≤ size i)
    (nRows : ∀ i ∈ S, 0 ≤ rows i)
    (horizontal : ∀ i ∈ S, rows i ≤ uses i)
    (byLabel : ∀ i ∈ S, occ i ≤ cap * size i)
    (byRow : ∀ i ∈ S, occ i ≤ rows i * uses i) :
    H * ∑ i ∈ S, occ i ≤ (cap + 1) * ∑ i ∈ S, size i * uses i := by
  rw [mul_sum, mul_sum]
  refine sum_le_sum fun i hi => ?_
  have ns : 0 ≤ size i := (sq_nonneg H).trans (floorSize i hi)
  have nu := (nRows i hi).trans (horizontal i hi)
  rcases le_total (rows i) H with low | high
  · have r : H * rows i ≤ size i := by
      nlinarith only [mul_le_mul_of_nonneg_left low nH.le, floorSize i hi]
    nlinarith only [mul_le_mul_of_nonneg_left (byRow i hi) nH.le,
      mul_le_mul_of_nonneg_right r nu, mul_nonneg nc (mul_nonneg ns nu)]
  · have r := high.trans (horizontal i hi)
    nlinarith only [mul_le_mul_of_nonneg_left (byLabel i hi) nH.le,
      mul_le_mul_of_nonneg_left r (mul_nonneg nc ns), mul_nonneg ns nu]

/-- Equalizing two weights increases the expectation numerator for
sampling without replacement, with coefficient c for taking both. -/
theorem smoothing {a b c d e : ℝ} (nc : 0 ≤ c) :
    a * b * c + (a + b) * d + e ≤
    ((a + b) / 2) ^ 2 * c + (a + b) * d + e := by
  nlinarith only [mul_nonneg (sq_nonneg (a-b)) nc]

#print axioms charge
#print axioms smoothing
end TransverseCharge
