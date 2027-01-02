import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedRatios
open Finset
variable {C X : Type*} [Fintype C] [Fintype X]

/-- A large inner product with a short row in the approximating subspace
    forces a large projection of the corresponding character row. -/
theorem energy (projected row : C → ℝ) (a n : ℝ) (ha : 0 ≤ a)
    (inner : a*n ≤ ∑ c, projected c * row c)
    (norm : ∑ c, (row c)^2 ≤ n) :
    a^2*n ≤ ∑ c, (projected c)^2 := by
  have h : 0 ≤ ∑ c, ((projected c)^2 - 2*a*(projected c*row c)
                 + a^2*(row c)^2) := by
    apply sum_nonneg
    intro c _
    nlinarith [sq_nonneg (projected c - a*row c)]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum] at h
  linarith [mul_le_mul_of_nonneg_left inner ha,
    mul_le_mul_of_nonneg_left norm (sq_nonneg a)]

/-- The full projection trace bounds the number of successful rows even
    when the approximating ratios are undefined everywhere else. -/
theorem rows (good : Finset X) (e : X → ℝ) (a n rank : ℝ) (hn : 0 < n)
    (he : ∀ x, 0 ≤ e x) (lower : ∀ x ∈ good, a^2*n ≤ e x)
    (trace : ∑ x, e x = rank*n) : (good.card : ℝ)*a^2 ≤ rank := by
  have h : ∑ _x ∈ good, a^2*n ≤ rank*n := by
    rw [← trace]
    exact le_trans (sum_le_sum lower)
      (sum_le_sum_of_subset_of_nonneg (subset_univ good) (fun i _ _ => he i))
  rw [sum_const, nsmul_eq_mul, ← mul_assoc] at h
  exact le_of_mul_le_mul_right h hn

/-- Swapping a centered segment's signs keeps the next endpoint in range. -/
theorem orient (s d K : ℝ) (hs : |s| ≤ K) (hd : |d| ≤ K) :
    |s+d| ≤ K ∨ |s-d| ≤ K := by
  rw [abs_le] at hs hd
  rw [abs_le, abs_le]
  rcases le_total 0 s with u | u <;> rcases le_total 0 d with v | v
  · right; constructor <;> linarith
  · left; constructor <;> linarith
  · left; constructor <;> linarith
  · right; constructor <;> linarith

#print axioms energy
#print axioms rows
#print axioms orient
end OrderedRatios
