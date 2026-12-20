import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace CubicReplica
open Finset

/-- The degree-three monomial gives only a constant and pairs
in the sum at opposite displacements about the midpoint. -/
theorem replica (a b c x y z : ℝ) :
    (a+x)*(b+y)*(c+z) + (a-x)*(b-y)*(c-z) =
      2*a*b*c + 2*c*x*y + 2*b*x*z + 2*a*y*z := by
  ring

/-- The raw pair coefficients. The fresh sign cancels in their sum. -/
theorem fresh (h j t s : ℝ) :
    (2*(h+t*((1+s)/2)) + 2*(j+t*((1-s)/2)) = 2*(h+j+t)) ∧
    (2*(h+t*((1+s)/2)) - 2*(j+t*((1-s)/2)) = 2*t*s + 2*(h-j)) := by
  constructor <;> ring

/-- The three edges used after (11), with their residuals retained.
a,b,c,d are the four reference probabilities in order 00,10,01,11.
x,y,z,w are the masses at 0, e11, g*, g*+e10. -/
theorem threeEdges (a b c d x y z w : ℝ) :
    a * (a*d*z - b*c*x) =
    a*d*(a*z-b*w) + b*d*(a*w-c*y) + b*c*(d*y-a*x) := by ring

/-- Average squared norm of a signed matrix sum, coordinates of each
matrix indexed by R. Orthogonality of signs suffices. -/
theorem orthogonal {Ω I R : Type} [Fintype Ω] [Fintype I] [Fintype R]
    [DecidableEq I] (p : Ω → ℝ) (s : Ω → I → ℝ) (A : I → R → ℝ)
    (h : ∀ i j, ∑ w, p w * s w i * s w j = if i=j then 1 else 0) :
    ∑ w, p w * ∑ r, (∑ i, s w i * A i r)^2 = ∑ i, ∑ r, (A i r)^2 := by
  have h1 (r : R) (i : I) :
      ∑ w, p w * (s w i * A i r) * (∑ j, s w j * A j r) = (A i r)^2 := by
    simp only [mul_sum]
    rw [sum_comm]
    calc
      _ = ∑ j, (∑ w, p w * s w i * s w j) * (A i r * A j r) := by
        apply sum_congr rfl
        intro j _
        rw [sum_mul]
        apply sum_congr rfl
        intro w _
        ring
      _ = _ := by simp [h, pow_two]
  simp only [mul_sum]
  rw [sum_comm, sum_comm (f := fun i r => (A i r)^2)]
  apply sum_congr rfl
  intro r _
  simp only [pow_two, ← mul_assoc, mul_sum, sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [← pow_two, ← h1]
  apply sum_congr rfl
  intro w _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  ring

/-- Frobenius estimate for a single swapped block of (12). -/
theorem swap {I : Type} [Fintype I] (u v : I → ℝ) (M : ℝ)
    (hu : ∑ i, u i ^ 2 ≤ M) (hv : ∑ i, v i ^ 2 ≤ M) :
    ∑ i, ∑ j, (u i * v j + v i * u j)^2 ≤ 4*M^2 := by
  have hu0 : 0 ≤ ∑ i, u i ^ 2 := sum_nonneg fun i _ => sq_nonneg _
  have hv0 : 0 ≤ ∑ i, v i ^ 2 := sum_nonneg fun i _ => sq_nonneg _
  calc
    _ ≤ ∑ i, ∑ j, (2*u i^2*v j^2 + 2*v i^2*u j^2) := by
      apply sum_le_sum
      intro i _
      apply sum_le_sum
      intro j _
      nlinarith only [sq_nonneg (u i * v j - v i * u j)]
    _ = 4 * (∑ i, u i ^ 2) * (∑ i, v i ^ 2) := by
      simp only [sum_add_distrib, ← mul_sum, ← sum_mul]
      ring
    _ ≤ _ := by
      rw [mul_assoc, pow_two]
      exact mul_le_mul_of_nonneg_left (mul_le_mul hu hv hv0 (hu0.trans hu)) (by norm_num)

#print axioms replica
#print axioms fresh
#print axioms threeEdges
#print axioms orthogonal
#print axioms swap
end CubicReplica
