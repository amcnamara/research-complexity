import Threshold
import Mathlib.Tactic.LinearCombination

namespace WeightError
open Finset

variable {F : Type} [Fintype F]

/-- Z is upper incidence and s the face signs. -/
def upper (Z : F → F → ℝ) (s h : F → ℝ) (i : F) : ℝ :=
  ∑ j, Z i j * s j * h j

/-- Both uses of the signed upper interval transformation in (8). -/
theorem twice [DecidableEq F] (Z : F → F → ℝ) (s h : F → ℝ)
    (sign : ∀ i, s i * s i = 1)
    (interval : ∀ i j, (∑ k, Z i k * s k * Z k j) = if i = j then s i else 0)
    (top : ℝ) (unit : top * top = 1) (i : F) :
    top * upper Z s (fun k => top * upper Z s h k) i = h i := by
  unfold upper
  calc
    _ = ∑ k, ∑ j, (Z i k * s k * Z k j) * (s j * h j) := by
      simp_rw [mul_sum]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro j _
      linear_combination Z i k * s k * Z k j * s j * h j * unit
    _ = ∑ j, (if i = j then s i else 0) * (s j * h j) := by
      rw [sum_comm]
      simp_rw [← sum_mul, interval]
    _ = _ := by simp [← mul_assoc, sign]

/-- Sum signed common lower faces first. With Euler this is the
    indicator of nonempty intersection. -/
theorem collapse (Z meet : F → F → ℝ) (s e : F → ℝ)
    (euler : ∀ l j, (∑ k, Z k l * s k * Z k j) = meet l j)
    (l : F) (top : ℝ) :
    (∑ k, Z k l * s k * (top * upper Z s e k)) =
      top * ∑ j, meet l j * s j * e j := by
  unfold upper
  calc
    _ = top * ∑ k, ∑ j, (Z k l * s k * Z k j) * (s j * e j) := by
      simp_rw [mul_sum]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro j _
      ring
    _ = _ := by
      rw [sum_comm]
      simp_rw [← sum_mul, euler, ← mul_assoc]

omit [Fintype F] in
/-- At the prescribed first failing error, the chosen group vanishes.
    The sum ranges only over the faces meeting that group. -/
theorem lose (S : Finset F) (positive : 0 < (S.card : ℝ))
    (s : F → ℝ) (sign : ∀ j, s j * s j = 1)
    (top value : ℝ) (unit : top * top = 1) :
    value + value * top *
      (∑ j ∈ S, s j * (-(top * s j) / (S.card : ℝ))) = 0 := by
  have e (j : F) : s j * (-(top * s j) / (S.card : ℝ)) =
      -top / (S.card : ℝ) := by
    rw [← mul_div_assoc]
    congr 1
    linear_combination -top * sign j
  simp_rw [e, sum_const, nsmul_eq_mul]
  rw [mul_div_cancel₀ _ positive.ne']
  linear_combination -value * unit

end WeightError

#print axioms WeightError.twice
#print axioms WeightError.collapse
#print axioms WeightError.lose
