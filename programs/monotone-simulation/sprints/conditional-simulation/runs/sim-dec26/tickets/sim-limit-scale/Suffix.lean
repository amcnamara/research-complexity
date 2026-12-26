import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Suffix

open Finset

/-- Restart only when the promised strategy has not finished in H
    steps. Eliding repeated reads can only decrease the length. -/
theorem restart (j h z : ℕ) (early : j ≤ h → z ≤ j)
    (late : h < j → z ≤ h + h) : z ≤ 2 * min j h := by omega

theorem localCost (c d r j h : ℝ) (hc : 0 < c) (hd : 0 < d) (hr : 0 < r) :
    2*d*c*r*min j h ≤ 2*d^2*c*r^2 + d^2*h^2 +
      c^2*r^2*(if d*r < j then 1 else 0) := by
  split_ifs with hj
  · have e := mul_le_mul_of_nonneg_left (min_le_right j h)
        (show 0 ≤ 2*d*c*r by positivity)
    linarith only [e, sq_nonneg (d*h-c*r), show 0 ≤ d^2*c*r^2 by positivity]
  · have e := mul_le_mul_of_nonneg_left ((min_le_left j h).trans (le_of_not_gt hj))
        (show 0 ≤ 2*d*c*r by positivity)
    linarith only [e, show 0 ≤ d^2*h^2 by positivity]

/-- The two moments need not be independent. A lower bound of 4dr on
    the minimum selected cost supplies rich by the restart inequality. -/
theorem long {X : Type} (s : Finset X) (w J H : X → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i = 1)
    (c d r : ℝ) (hc : 0 < c) (hd : 0 < d) (hr : 0 < r)
    (mom : ∑ i ∈ s, w i * (H i)^2 ≤ c*r^2)
    (rich : 2*d*r ≤ ∑ i ∈ s, w i * min (J i) (H i)) :
    d^2 ≤ c * ∑ i ∈ s, w i * (if d*r < J i then 1 else 0) := by
  have aux := sum_le_sum (s := s) (fun i hi =>
    mul_le_mul_of_nonneg_left (localCost c d r (J i) (H i) hc hd hr) (pos i hi))
  simp_rw [mul_add, mul_left_comm (w _) (2*d*c*r), mul_left_comm (w _) (d^2),
    mul_left_comm (w _) (c^2*r^2)] at aux
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← sum_mul, mass,
    ← mul_sum, ← mul_sum] at aux
  have a := mul_le_mul_of_nonneg_left mom (sq_nonneg d)
  have b := mul_le_mul_of_nonneg_left rich (show 0 ≤ 2*d*c*r by positivity)
  apply le_of_mul_le_mul_left _ (show 0 < c*r^2 by positivity)
  linarith only [aux,a,b]

/-- If the branch is fixed, the clip endpoint comparison is incompatible
    with a positive signed gap at the two placements. -/
theorem fixedBranch (yes no gap : ℝ) (ordered : yes ≤ no)
    (hi : (1+gap)/2 ≤ yes) (lo : no ≤ (1-gap)/2) : gap ≤ 0 := by linarith

#print axioms restart
#print axioms localCost
#print axioms long
#print axioms fixedBranch

end Suffix
