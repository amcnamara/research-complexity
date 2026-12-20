import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace RealShift
open Finset

/-- The signed projection with matching letters and complements
removed detects the six-letter contrast. -/
theorem six (a : Fin 4 → ℝ) (k : Fin 4) :
    ∑ i ∈ univ.erase k, a i = (∑ i, a i) - a k := by
  rw [eq_sub_iff_add_eq]
  exact sum_erase_add _ _ (mem_univ k)

/-- Combining variances with the correlation contraction. -/
theorem site (m n a b c joint : ℝ)
    (corr : 2*joint ≤ 2*m*n+c*(a+b)) :
    2*joint ≤ m^2+c*a+(n^2+c*b) := by
  linarith [sq_nonneg (m-n)]

/-- The width-three cancellation on all directed differences.
Encode t-v in balanced ternary with digits 0,1,2 for -1,0,1.
Row order is 000 through 111. Omit each diagonal and antipode. -/
theorem differences (f : ℕ → ℝ) :
    f 4 + f 10 + f 1 + f 12 + f 3 + f 9 - f 22 - f 19 - f 10
    - f 21 - f 12 - f 9 - f 16 - f 7 - f 4 - f 15 - f 12 - f 3
    + f 25 + f 16 + f 22 + f 15 + f 21 + f 12 - f 14 - f 5 - f 11
    - f 4 - f 10 - f 1 + f 23 + f 14 + f 11 + f 22 + f 19 + f 10
    + f 17 + f 14 + f 5 + f 16 + f 7 + f 4 - f 17 - f 23 - f 14
    - f 25 - f 16 - f 22 = 0 := by
  ring

/-- Accounting for the Fourier coefficient budget on each term after
a rare-sector projection. -/
theorem budget {J : Type} [Fintype J] (c e : J → ℝ) (t B : ℝ)
    (nonneg : ∀ j, 0 ≤ c j) (tail : ∀ j, e j ≤ t)
    (ht : 0 ≤ t) (bound : ∑ j, c j ≤ B) :
    ∑ j, c j * e j ≤ B*t := by
  have h := sum_le_sum (s := univ) fun j _ =>
    mul_le_mul_of_nonneg_left (tail j) (nonneg j)
  rw [← sum_mul] at h
  exact h.trans (mul_le_mul_of_nonneg_right bound ht)

#print axioms six
#print axioms site
#print axioms differences
#print axioms budget
end RealShift
