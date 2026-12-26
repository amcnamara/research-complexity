import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

namespace CoefficientLift
open Finset
variable {X I J : Type*}

/-- The coefficient at a fixed output may only see some assignments.
    Here G is the cheap list, evaluated before the linear map. -/
theorem local_cost [Fintype X] (cols : Finset I) (small : Finset J)
    (entry : J → X → ℝ) (target : X → ℝ)
    (weight : I → ℝ) (col : I → X → ℝ)
    (locality : ∀ j ∈ small, ∀ x, entry j x ≠ 0 →
      target x = ∑ i ∈ cols, weight i * col i x) :
    ∑ j ∈ small, |∑ x, entry j x * target x| ≤
      ∑ i ∈ cols, |weight i| * ∑ j ∈ small, |∑ x, entry j x * col i x| := by
  have eq (j) (hj : j ∈ small) :
      ∑ x, entry j x * target x =
      ∑ i ∈ cols, weight i * ∑ x, entry j x * col i x := by
    simp_rw [mul_sum]
    rw [sum_comm (s := cols)]
    refine sum_congr rfl fun x _ => ?_
    by_cases e : entry j x = 0
    · simp [e]
    rw [locality j hj x e, mul_sum]
    exact sum_congr rfl (fun i _ => mul_left_comm _ _ _)
  calc
    _ ≤ ∑ j ∈ small, ∑ i ∈ cols, |weight i * ∑ x, entry j x * col i x| := by
      refine sum_le_sum fun j hj => ?_
      rw [eq j hj]
      exact abs_sum_le_sum_abs _ _
    _ = _ := by
      rw [sum_comm]
      simp_rw [abs_mul, mul_sum]

#print axioms local_cost
end CoefficientLift
