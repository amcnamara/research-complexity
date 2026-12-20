import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RankClassical
open Finset

/-- One output label and one component of the posterior projection.
The cross term is fixed by the new conditional mean, even at zero mass. -/
theorem displacement {ι : Type*} [Fintype ι] (p x : ι → ℝ) (m : ℝ)
    (mean : ∑ i, p i * x i = (∑ i, p i) * m) :
    ∑ i, p i * (x i - m)^2 = ∑ i, p i * (x i)^2 - (∑ i, p i)*m^2 := by
  calc
    _ = ∑ i, (p i * (x i)^2 - p i * x i * (2*m) + p i * m^2) := by
      exact sum_congr rfl fun i _ => by ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, mean]
      ring

theorem smallStep (T : ℕ) (h : 0 < T) (a : ℕ → ℝ)
    (loss : a 0 - a T ≤ 1) :
    ∃ j < T, T * (a j - a (j+1)) ≤ 1 := by
  by_contra! bad
  have sum : ∑ _ ∈ range T, (1:ℝ) < ∑ j ∈ range T, T * (a j - a (j+1)) :=
    sum_lt_sum_of_nonempty (nonempty_range_iff.mpr h.ne')
      fun j hj => bad j (mem_range.mp hj)
  rw [← mul_sum, sum_range_sub', sum_const, card_range, nsmul_eq_mul, mul_one] at sum
  exact (not_lt_of_ge (mul_le_of_le_one_right (Nat.cast_nonneg T) loss)) sum

theorem capExponent (p n : ℝ) (hc : 32*n ≤ p) (hn : 6 ≤ n) :
    n^2+n*p/4-(n-1)*p/2 ≤ -(n*p)/8 := by
  nlinarith [mul_nonneg (show 0 ≤ n by linarith) (sub_nonneg.mpr hc),
    mul_nonneg (show 0 ≤ p by linarith) (sub_nonneg.mpr hn)]

#print axioms displacement
#print axioms smallStep
#print axioms capExponent
end RankClassical
