import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic

namespace BrokenSymmetry

open Finset

/-- The first Johnson–Loewy–London inequality in the intermediate
factor dimension, stated directly for a nonnegative decomposition.
For the two triangular arrays take their block diagonal sum. -/
theorem traceBound {I J : Type*} [Fintype I] [Fintype J]
    (a : J → I → I → ℝ) (nn : ∀ o i j, 0 ≤ a o i j)
    (rectangle : ∀ o i j, a o i i * a o j j = a o i j * a o j i)
    (M : I → I → ℝ) (eq : ∀ i j, M i j = ∑ o, a o i j) :
    (∑ i, M i i)^2 ≤ (Fintype.card J : ℝ) * ∑ i, ∑ j, M i j * M j i := by
  classical
  have bound (o : J) : (∑ i, a o i i)^2 ≤ ∑ i, ∑ j, a o i j * M j i := by
    rw [sq, sum_mul]
    refine sum_le_sum fun i _ => ?_
    rw [mul_sum]
    refine sum_le_sum fun j _ => ?_
    rw [rectangle, eq j i]
    exact mul_le_mul_of_nonneg_left
      (single_le_sum (f := fun b => a b j i) (fun b _ => nn b j i) (mem_univ o)) (nn o i j)
  calc
    _ = (∑ o, ∑ i, a o i i)^2 := by
      simp_rw [eq]
      rw [sum_comm]
    _ ≤ (Fintype.card J : ℝ) * ∑ o, (∑ i, a o i i)^2 := by
      rw [← card_univ]
      exact sq_sum_le_card_mul_sum_sq
    _ ≤ (Fintype.card J : ℝ) * ∑ o, ∑ i, ∑ j, a o i j * M j i :=
      mul_le_mul_of_nonneg_left (sum_le_sum (fun o _ => bound o)) (Nat.cast_nonneg _)
    _ = _ := by
      congr 1
      rw [sum_comm]
      refine sum_congr rfl (fun i _ => ?_)
      rw [sum_comm]
      refine sum_congr rfl (fun j _ => ?_)
      rw [← sum_mul, ← eq]

#print axioms traceBound

end BrokenSymmetry
