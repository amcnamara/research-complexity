import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RankNN
open Finset

/-- The fourth-power triangular projection step before Frobenius
Cauchy–Schwarz. m is an arbitrary nested family of column masks. -/
theorem triangular {ι κ : Type*} [Fintype ι] [Fintype κ] [LinearOrder κ]
    (A : ι → κ → ℝ) (m : ι → κ → Prop) [∀ u i, Decidable (m u i)]
    (nested : ∀ u i j, i ≤ j → m u i → m u j)
    (B : ι → κ → ℝ) (masked : ∀ u i, B u i = if m u i then A u i else 0) :
    (∑ i, ∑ j, (∑ u, B u i * B u j)^2) ≤
    2 * (∑ i, ∑ j, (∑ u, B u i * A u j)^2) := by
  have upper (i j : κ) (h : i ≤ j) :
      (∑ u, B u i * B u j) = ∑ u, B u i * A u j := by
    apply sum_congr rfl
    intro u _
    by_cases h' : m u i
    · rw [masked u j, if_pos (nested u i j h h')]
    · rw [masked u i, if_neg h', zero_mul, zero_mul]
  let c := fun i j => (∑ u, B u i * A u j)^2
  have swap : (∑ i, ∑ j, c j i) = ∑ i, ∑ j, c i j := sum_comm
  calc
    _ ≤ ∑ i, ∑ j, (c i j + c j i) := by
      refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
      rcases le_total i j with h | h
      · rw [upper _ _ h]
        exact le_add_of_nonneg_right (sq_nonneg _)
      · have rev : (∑ u, B u i * B u j) = ∑ u, B u j * B u i :=
          sum_congr rfl fun u _ => mul_comm _ _
        rw [rev, upper _ _ h]
        exact le_add_of_nonneg_left (sq_nonneg _)
    _ = _ := by
      simp only [sum_add_distrib]
      rw [swap, two_mul]

#print axioms triangular
end RankNN
