import Mathlib

open Finset
namespace ParityQuery

variable {Y U : Type*} [Fintype Y] [Fintype U]

/-- The orthogonality estimate with a possibly fractional prefix side
    conditional on each image y. -/
theorem rectangle [DecidableEq Y] (L : Y → U → ℝ) (a : Y → ℝ) (b : U → ℝ)
    (N A B : ℝ) (pos : 0 ≤ N)
    (row : ∀ y z, ∑ u, L y u * L z u = if y = z then N else 0)
    (left : ∑ y, (a y)^2 ≤ A) (right : ∑ u, (b u)^2 ≤ B) :
    (∑ u, (∑ y, a y * L y u) * b u)^2 ≤ N * A * B := by
  classical
  have parseval : ∑ u, (∑ y, a y * L y u)^2 = N * ∑ y, (a y)^2 := by
    calc
      _ = ∑ y, ∑ z, ∑ u, a y * a z * (L y u * L z u) := by
        simp_rw [sq, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro y _
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun z _ =>
          Finset.sum_congr rfl fun u _ => by ring
      _ = _ := by
        simp_rw [← Finset.mul_sum, row]
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun y _ => by simp [mul_ite, sq, mul_comm]
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
      (fun u => ∑ y, a y * L y u) b
  refine h.trans (mul_le_mul ?_ right (by positivity) ?_)
  · rw [parseval]
    exact mul_le_mul_of_nonneg_left left pos
  · exact mul_nonneg pos (le_trans (by positivity) left)

/-- Sum signed leaf biases using squared masses, charging the square
    root of the number of leaves. -/
theorem leaves {ι : Type*} [Fintype ι] (bias mass : ι → ℝ)
    (N : ℝ) (bound : ∀ i, (bias i)^2 ≤ mass i * N)
    (one : ∑ i, mass i = 1) :
    (∑ i, bias i)^2 ≤ (Fintype.card ι : ℝ) * N := by
  have x := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : ι => (1 : ℝ)) bias
  have y := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  rw [← Finset.sum_mul, one, one_mul] at y
  simpa using x.trans (mul_le_mul_of_nonneg_left y (by positivity))

#print axioms rectangle
#print axioms leaves
end ParityQuery
