import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SwitchGrid
open Finset

/-- The conservative first-digit threshold never overstates the true
    frequency and loses at most three grid units, even at either cap. -/
theorem bin (k p y j : ℝ) (hp : 0 ≤ p) (hm : p ≤ k)
    (he : |p-y| ≤ 1)
    (lo : j = 0 ∨ j + 1 ≤ y)
    (hi : j = k-1 ∨ y ≤ j+2) : j ≤ p ∧ p ≤ j+3 := by
  rw [abs_le] at he
  rcases lo with a|a <;> rcases hi with b|b <;> constructor <;> linarith

/-- The lower bins cover every set of mass at most two on any
    admitted prefix array, even if it has no known mask law. -/
theorem eligible {n : ℕ} (I : Finset (Fin n)) (j p : Fin n → ℝ)
    (k m : ℝ) (hk : 0 < k) (hm : 0 < m)
    (h : ∀ i, j i*m ≤ k*p i)
    (small : ∑ i ∈ I, p i ≤ 2*m) :
    ∑ i ∈ I, j i ≤ 2*k := by
  apply le_of_mul_le_mul_right _ hm
  rw [sum_mul]
  refine le_trans (sum_le_sum (fun i _ => h i)) ?_
  rw [← mul_sum]
  linarith [mul_le_mul_of_nonneg_left small hk.le]

/-- At the high-mass step, averaging over one deletion cannot
    hide a negative sign. -/
theorem induction_step (l m s F D : ℝ) (hl : 2 < l) (hd : 0 ≤ D)
    (large : 2*m < s) (sum : D = (l-2)*F + 2*m-s) : 0 ≤ F := by
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hl)
  linarith

/-- One extension of the subset table uses old entries and
    nonnegative pair terms when the new position is hit. -/
theorem extra (j : ℝ) :
    1 - (j+1) + (j+1)*j/2 = j*(j-1)/2 := by
  linarith

#print axioms bin
#print axioms eligible
#print axioms induction_step
#print axioms extra
end SwitchGrid
