import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Sibling
open Finset

/-- A second moment is controlled by the absolute sum of cross moments.
Here g is the actual test minus its decoder average. -/
theorem second {ι κ : Type*} [Fintype ι] [Fintype κ]
    (w v : ι → ℝ) (p : ι → κ → ℝ) (g : κ → ℝ)
    (hg : ∀ j, |g j| ≤ 2)
    (hv : ∀ i, ∑ j, p i j * g j = v i) :
    ∑ i, w i * (v i)^2 ≤ 2 * ∑ j, |∑ i, w i * v i * p i j| := by
  calc
    _ = ∑ i, ∑ j, w i * v i * (p i j * g j) := by
      apply sum_congr rfl
      intro i _
      rw [← mul_sum, hv]
      ring
    _ = ∑ j, (∑ i, w i * v i * p i j) * g j := by
      rw [sum_comm]
      simp_rw [sum_mul, mul_assoc]
    _ ≤ _ := by
      rw [mul_sum]
      apply sum_le_sum
      intro j _
      apply le_trans (le_abs_self _)
      rw [abs_mul, mul_comm 2]
      exact mul_le_mul_of_nonneg_left (hg j) (abs_nonneg _)

/-- Sign cancellation in the rare-letter second moment, omitting the
common denominator and the sign-independent diagonal term. -/
theorem cancel (d h s : ℝ) (hh : h = 2*(1-h)*d^2) :
    (1-h)*d^2*(1+s) + h*(1-s)/2 = h := by
  linarith [congrArg (fun x : ℝ => x * s) hh]

/-- Translate small-tail L1 disagreement into squared Hellinger loss. -/
theorem smallTail (d a h : ℝ) (hd : 0 < d) (ha : d/8 ≤ a)
    (cauchy : a^2 ≤ 12*d*h) : d/768 ≤ h := by
  apply le_of_mul_le_mul_left _ hd
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ a + d/8 by linarith)]

#print axioms second
#print axioms cancel
#print axioms smallTail
end Sibling
