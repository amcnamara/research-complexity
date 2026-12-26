import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- Unnormalized, finite real tables. B is any valid squared bilinear bound
for W. Each invocation concerns one split and one nonnegative test matrix. -/
namespace CutScore

open Finset Real

variable {X Y I : Type*} [Fintype X] [Fintype Y] [Fintype I]

def BilinearBound (W : X → Y → ℝ) (B : ℝ) : Prop :=
  ∀ (u : X → ℝ) (v : Y → ℝ),
    (∑ x, ∑ y, W x y * (u x * v y)) ^ 2 ≤
      B * ((∑ x, u x ^ 2) * ∑ y, v y ^ 2)

/-- The same bound applies to a vector amplitude after expanding in an
orthonormal basis of the column space and applying the triangle inequality. -/
theorem majorant (W H : X → Y → ℝ) (B : ℝ) (hw : ∀ x y, 0 ≤ W x y)
    (hh : ∀ x y, 0 ≤ H x y) (hB : BilinearBound W B)
    (u : I → X → ℝ) (v : I → Y → ℝ)
    (dom : ∀ x y, H x y ≤ ∑ i, u i x * v i y) :
    (∑ x, ∑ y, W x y * H x y) ^ 2 ≤
      (Fintype.card I : ℝ) * (B * ∑ i, (∑ x, u i x ^ 2) * ∑ y, v i y ^ 2) := by
  let M := fun i => ∑ x, ∑ y, W x y * (u i x * v i y)
  have h : (∑ x, ∑ y, W x y * H x y) ≤ ∑ i, M i := by
    unfold M
    rw [sum_comm (s := (univ : Finset I)) (t := (univ : Finset X))]
    apply sum_le_sum
    intro x _
    rw [sum_comm]
    apply sum_le_sum
    intro y _
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (dom x y) (hw x y)
  calc
    _ ≤ (∑ i, M i) ^ 2 := pow_le_pow_left₀
      (sum_nonneg fun x _ => sum_nonneg fun y _ => mul_nonneg (hw x y) (hh x y)) h 2
    _ ≤ (Fintype.card I : ℝ) * ∑ i, M i ^ 2 := by
      simpa using sum_mul_sq_le_sq_mul_sq univ (fun _ : I => (1 : ℝ)) M
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
      rw [mul_sum]
      exact sum_le_sum (fun i _ => hB (u i) (v i))

/-- r nonnegative products, written as squares of their nonnegative
singleton factors, suffice to cap every weighted test by r times B. -/
theorem mixture (W P : X → Y → ℝ) (B : ℝ) (hw : ∀ x y, 0 ≤ W x y)
    (hB : BilinearBound W B) (u : I → X → ℝ) (v : I → Y → ℝ)
    (hu : ∀ i x, 0 ≤ u i x) (hv : ∀ i y, 0 ≤ v i y)
    (mix : ∀ x y, P x y = ∑ i, (u i x * v i y) ^ 2) :
    (∑ x, ∑ y, W x y * √(P x y)) ^ 2 ≤
      (Fintype.card I : ℝ) * (B * ∑ x, ∑ y, P x y) := by
  have dom (x : X) (y : Y) : √(P x y) ≤ ∑ i, u i x * v i y := by
    have h (i : I) (_ : i ∈ univ) := mul_nonneg (hu i x) (hv i y)
    rw [Real.sqrt_le_left (sum_nonneg h), mix]
    exact sum_sq_le_sq_sum_of_nonneg h
  have mass : (∑ x, ∑ y, P x y) = ∑ i, (∑ x, u i x ^ 2) * ∑ y, v i y ^ 2 := by
    simp_rw [mix, mul_pow]
    simp_rw [sum_comm (s := (univ : Finset Y)) (t := (univ : Finset I))]
    rw [sum_comm]
    simp_rw [← mul_sum, ← sum_mul]
  rw [mass]
  exact majorant W _ B hw (fun _ _ => Real.sqrt_nonneg _) hB u v dom

#print axioms majorant
#print axioms mixture

end CutScore
