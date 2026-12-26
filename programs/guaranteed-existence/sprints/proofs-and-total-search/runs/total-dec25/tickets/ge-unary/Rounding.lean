import Mathlib.Algebra.Order.Round
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Floor
import Mathlib.Tactic.Ring

/-! Signed integer proof replacement given a rational decomposition into moves.
No independence or integral generation is needed once the coordinates are given. -/
namespace UnaryRounding

variable {J H X : Type}

theorem replace (S : Finset J) (T : Finset H) (V : J → X → ℤ)
    (z : J → ℤ) (u : J → ℚ) (g : H → J → ℤ) (a : H → ℚ)
    (proof : ∀ x, ∑ j ∈ S, z j * V j x = 1)
    (moves : ∀ i ∈ T, ∀ x, ∑ j ∈ S, g i j * V j x = 0)
    (coord : ∀ j ∈ S, (z j : ℚ) - u j = ∑ i ∈ T, a i * (g i j : ℚ)) :
    ∃ y : J → ℤ, (∀ x, ∑ j ∈ S, y j * V j x = 1) ∧
      ∑ j ∈ S, |(y j : ℚ)| ≤
        ∑ j ∈ S, |u j| + (1 / 2 : ℚ) * ∑ i ∈ T, ∑ j ∈ S, |(g i j : ℚ)| := by
  let y := fun j => z j - ∑ i ∈ T, round (a i) * g i j
  refine ⟨y, ?_, ?_⟩
  · intro x
    simp only [y, sub_mul, Finset.sum_sub_distrib, proof x, Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm]
    simp only [← Finset.mul_sum]
    rw [Finset.sum_eq_zero (fun i hi => by rw [moves i hi x, mul_zero]), sub_zero]
  · rw [Finset.sum_comm (s := T), Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro j hj
    have dec : (y j : ℚ) = u j + ∑ i ∈ T, (a i - round (a i)) * (g i j : ℚ) := by
      simp only [y, Int.cast_sub, Int.cast_sum, Int.cast_mul, sub_mul,
        Finset.sum_sub_distrib, ← coord j hj]
      ring
    rw [dec]
    apply (abs_add_le _ _).trans
    apply add_le_add_left
    apply (Finset.abs_sum_le_sum_abs _ _).trans
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_right (abs_sub_round (a i)) (abs_nonneg _)

#print axioms replace
end UnaryRounding
