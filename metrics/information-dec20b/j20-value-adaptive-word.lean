import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WordTree
open Finset
variable {V : Type*} [Fintype V]

/-- s i and t i are continuation laws selected by the first answer i.
The distance is the absolute sum, twice TV. -/
theorem continuation (p q : V → ℝ) (s t : V → V → ℝ)
    (hp : ∀ i, 0 ≤ p i) (ht : ∀ i j, 0 ≤ t i j)
    (np : ∑ i, p i = 1) (nt : ∀ i, ∑ j, t i j = 1)
    (e : ℝ) (hs : ∀ i, ∑ j, |s i j - t i j| ≤ e) :
    ∑ i, ∑ j, |p i * s i j - q i * t i j| ≤
      (∑ i, |p i - q i|) + e := by
  calc
    _ ≤ ∑ i, ∑ j, (|p i - q i| * t i j + p i * |s i j - t i j|) := by
      refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
      rw [show p i * s i j - q i * t i j =
          (p i - q i) * t i j + p i * (s i j - t i j) by ring]
      apply (abs_add_le _ _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (hp i), abs_of_nonneg (ht i j)]
    _ ≤ ∑ i, (|p i - q i| + p i * e) := by
      refine sum_le_sum fun i _ => ?_
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, nt, mul_one]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (hs i) (hp i))
    _ = _ := by rw [sum_add_distrib, ← sum_mul, np, one_mul]

theorem refresh (a : ℝ) :
    (1-a)^2 / 2 + 7*a*(1-a)/9 ≤ 1/2 - 2*a/9 := by
  nlinarith [sq_nonneg a]

/-- Lower bounds from independent groups after paying for side data. -/
theorem prices (r s d : ℝ) (hd : d ≤ 2/10^12)
    (hr : (1/2 - 2/10^7 - (1/2 - 1/10^5))^2 ≤ r + d)
    (hs : 2/3*(14/27 - 2/10^7 - (1/2 - 1/10^5))^2 ≤ s + d) :
    0 < r ∧ 1/5000 < s := by
  constructor <;> linarith

#print axioms continuation
#print axioms refresh
#print axioms prices
end WordTree
