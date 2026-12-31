import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace FreshRows
open Finset

/-- If two edges are saturated, either factor at a shared endpoint
is pinned by crossing it with the opposite endpoint of the other edge. -/
theorem pin (a b x y : ℝ) (hx : 0 < x) (hy : 0 < y)
    (left : b * x ≤ a * x) (right : a * y ≤ b * y) : a = b :=
  le_antisymm (le_of_mul_le_mul_right right hy) (le_of_mul_le_mul_right left hx)

/-- Two matchings on a cycle. Edge i in the second matching goes to
column σ i in the first one. Each edge is allowed its own primal and
dual representatives. Only single-term domination is used on crosses. -/
theorem balanced {I : Type} [Fintype I] (σ : Equiv.Perm I)
    (a b x y : I → ℝ) (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (row1 : ∀ i, b i * x i ≤ a i * x i)
    (row2 : ∀ i, a i * y i ≤ b i * y i)
    (col1 : ∀ i, a (σ i) * y i ≤ a (σ i) * x (σ i))
    (col2 : ∀ i, b i * x (σ i) ≤ b i * y i) :
    (∏ i, a i * x i) = ∏ i, b i * y i := by
  have ab : a = b := funext fun i => pin _ _ _ _ (hx i) (hy i) (row1 i) (row2 i)
  have yx : ∀ i, x (σ i) = y i := by
    intro i
    exact pin _ _ _ _ (ha (σ i)) (hb i)
      (by rw [mul_comm (y i), mul_comm (x (σ i))]; exact col1 i)
      (by rw [mul_comm (x (σ i)), mul_comm (y i)]; exact col2 i)
  rw [prod_mul_distrib, prod_mul_distrib, ab]
  congr 1
  rw [← Equiv.prod_comp σ x]
  exact prod_congr rfl (fun i _ => yx i)

#print axioms pin
#print axioms balanced
end FreshRows
