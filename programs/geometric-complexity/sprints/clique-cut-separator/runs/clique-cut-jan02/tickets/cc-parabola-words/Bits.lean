import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleBits

/-- The score delta is the signed score favoring the desired bit.
A compulsory endpoint has nonpositive delta, even for signed readings. -/
theorem noReturn (w a b t : ℝ) (hw : 0 < w)
    (h : w ≤ (1-t)*a+t*b) (ht : 0 ≤ t) (hu : t ≤ 1) :
    0 < a ∨ 0 < b := by
  by_contra! hn
  linarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hu) hn.1,
    mul_nonpos_of_nonneg_of_nonpos ht hn.2]

/-- Cost of a wrong bit less the assigned incidence, and exact total. -/
theorem reserve (s u : ℝ) (hu : 0 ≤ u) (hs : u ≤ s) :
    0 ≤ |s| + s - u ∧ (|s| + s - u) + u = 2*s := by
  rw [abs_of_nonneg (hu.trans hs)]
  constructor <;> linarith

variable {ι : Type*}
open Finset

/-- Allocate a single correction across all wrong bits, with its signed
part carried by one distinguished bit. -/
theorem firstWrong (I : Finset ι) (r s : ℝ)
    (hr : 0 ≤ r) (hs : s ≤ 1) (j : ι) (hj : j ∈ I) [DecidableEq ι] :
    (∀ i ∈ I, 0 ≤ (1 + if i = j then r-s else 0)/2) ∧
    ∑ i ∈ I, (1 + if i = j then r-s else 0)/2 =
      ((I.card : ℝ) + r - s)/2 := by
  constructor
  · intro i _
    split <;> linarith
  · simp only [div_eq_mul_inv]
    rw [← sum_mul, sum_add_distrib]
    simp [hj]
    ring

/-- Removing the anchor on a clean measuring label leaves the desired
incidence, even if the overall scale is unknown. -/
theorem clean (a b c r : ℝ) (ha : a ≠ 0) :
    (b*r+c) - (b*a/a)*r = c := by
  rw [mul_div_cancel_right₀ _ ha]
  ring

#print axioms noReturn
#print axioms reserve
#print axioms firstWrong
#print axioms clean
end TripleBits
