import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueSubsets
open Finset

/-- A fixed output-cell selector is measurable at the record.
For centred state indicators d, the conditional square of their
selected sum is bounded by the sum of absolute pair covariances. -/
theorem calibration {I Ω : Type} [Fintype I] [Fintype Ω]
    (p : Ω → ℝ) (d : I → Ω → ℝ) (use : I → Prop) [DecidablePred use]
    (cap : I → I → ℝ) (nn : ∀ i j, 0 ≤ cap i j)
    (cov : ∀ i j, ∑ w, p w * (d i w * d j w) ≤ cap i j) :
    ∑ w, p w * (∑ i, if use i then d i w else 0)^2 ≤ ∑ i, ∑ j, cap i j := by
  let e (i : I) (w : Ω) := if use i then d i w else 0
  have single (i j : I) : ∑ w, p w * (e i w * e j w) ≤ cap i j := by
    by_cases hi : use i
    · by_cases hj : use j
      · simpa [e, hi, hj] using cov i j
      · simpa [e, hj] using nn i j
    · simpa [e, hi] using nn i j
  change ∑ w, p w * (∑ i, e i w)^2 ≤ _
  simp_rw [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_le_sum
  intro i _
  rw [sum_comm]
  exact sum_le_sum (fun j _ => single i j)

/-- Given the selected true state, both resampled records have the
same refined posterior value u. Bound the change of an empirical mean. -/
theorem resample {I : Type} [Fintype I] (f g u : I → ℝ) :
    |(∑ i, f i) - ∑ i, g i| ≤ (∑ i, |f i - u i|) + ∑ i, |g i - u i| := by
  rw [← sum_sub_distrib, ← sum_add_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum (fun i _ => ?_))
  exact abs_sub_le _ _ _ |>.trans (by rw [abs_sub_comm (u i) (g i)])

#print axioms calibration
#print axioms resample
end ValueSubsets
