import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FaceWitness
open Finset
variable {ι : Type*} [Fintype ι]

-- Evaluate an affine functional on both lists. Its square is a legal score.
theorem zeros (u v : ι → ℝ) (h : ∑ i, u i ^ 2 = ∑ i, v i ^ 2)
    (hu : ∀ i, u i = 0) (j : ι) : v j = 0 := by
  have hv := single_le_sum (s := univ) (f := fun i => v i ^ 2)
    (fun i _ => sq_nonneg (v i)) (mem_univ j)
  rw [← h] at hv
  simp [hu] at hv
  nlinarith

-- Ordered distinct draws for two bits, including coincident bit indices.
theorem distinct [DecidableEq ι] (u v : ι → ℝ) :
    ∑ i, ∑ j ∈ univ.erase i, u i * v j =
        (∑ i, u i) * (∑ j, v j) - ∑ i, u i * v i := by
  rw [eq_sub_iff_add_eq, ← sum_add_distrib, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [sum_erase_add _ _ (mem_univ i), mul_sum]

-- The offset of a common center disappears in every signed square.
theorem center (x d : ι → ℝ) (a : ℝ) (h : ∑ i, d i = 0) :
    ∑ i, ((x i + d i)^2 - (x i)^2) =
    ∑ i, (2 * (x i - a) * d i + (d i)^2) := by
  have e : ∑ i, 2*a*d i = 0 := by rw [← mul_sum, h, mul_zero]
  conv_rhs => rw [← add_zero (∑ i, _), ← e, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

#print axioms zeros
#print axioms distinct
#print axioms center
end FaceWitness
