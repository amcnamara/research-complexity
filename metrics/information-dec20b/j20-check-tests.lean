import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace FullColumnTest

open Finset
variable {Z J : Type*} [Fintype Z] [Fintype J]

/-- Pair a full fitted suffix with any stochastic compression. Here a
    contains the unnormalized response deviations for every possible symbol. -/
theorem compress (R a : Z → J → ℝ) (p : Z → ℝ) (t : ℝ)
    (hr : ∀ z j, 0 ≤ R z j) (hs : ∀ z, ∑ j, R z j = 1)
    (hp : ∑ z, p z = 1) (ha : ∀ z j, |a z j| ≤ p z * t) :
    |∑ z, ∑ j, R z j * a z j| ≤ t := by
  calc
    _ ≤ ∑ z, |∑ j, R z j * a z j| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ z, p z * t := by
      apply sum_le_sum
      intro z _
      calc
        _ ≤ ∑ j, |R z j * a z j| := abs_sum_le_sum_abs _ _
        _ ≤ ∑ j, R z j * (p z * t) := by
          apply sum_le_sum
          intro j _
          rw [abs_mul, abs_of_nonneg (hr z j)]
          exact mul_le_mul_of_nonneg_left (ha z j) (hr z j)
        _ = _ := by rw [← sum_mul, hs, one_mul]
    _ = t := by rw [← sum_mul, hp, one_mul]

/-- No conditioning on the mass of the fitted column. -/
theorem weighted (m n x y a e : ℝ) (hy : |y| ≤ 1)
    (he : |m*x-n*y| ≤ a) (hm : |m-n| ≤ e) :
    |m*(x-y)| ≤ a+e := by
  rw [show m*(x-y)=m*x-n*y-(m-n)*y by ring]
  apply (abs_sub _ _).trans
  apply add_le_add he
  rw [abs_mul]
  exact (mul_le_of_le_one_right (abs_nonneg _) hy).trans hm

#print axioms compress
#print axioms weighted
end FullColumnTest
