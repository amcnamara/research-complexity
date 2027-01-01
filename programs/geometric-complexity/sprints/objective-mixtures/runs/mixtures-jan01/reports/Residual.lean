import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureResidual
open Finset

/-- A new column can be paid by one old column and the residual. -/
theorem completion (G T U tau : ℝ) :
    G + tau * T = (G + U) + (tau * T - U) := by ring

/-- Splitting one product on a paid rectangle. -/
theorem peel (x y c f i j δ : ℝ) :
    x*y = (x-δ*c*i)*y + δ*c*i*(y-δ*f*j) + δ^2*c*f*(i*j) := by ring

theorem charge (T left right c f w δ eps : ℝ)
    (split : T = left + right + δ^2*c*f*w)
    (scale : δ^2 * eps ≠ 0) :
    T / (δ^2 * eps) - c*f =
    (left + right + δ^2*c*f*(w-eps)) / (δ^2 * eps) := by
  rw [split, div_sub' scale]
  ring

/-- Even a convex mixture of the old columns loses on the omitted diagonal. -/
theorem omitted {Z : Type} [Fintype Z] (a loss : Z → ℝ)
    (ha : ∀ z, 0 ≤ a z) (hs : ∑ z, a z = 1)
    (gap : ∀ z, 1 ≤ loss z) :
    1 ≤ ∑ z, a z * loss z := by
  calc
    1 = ∑ z, a z := hs.symm
    _ ≤ ∑ z, a z * loss z :=
      sum_le_sum (fun i _ => le_mul_of_one_le_right (ha i) (gap i))

/-- Infeasibility at every retained mask, even allowing an arbitrary reading. -/
theorem diagonal {I : Type} [Fintype I] (c v : I → ℝ)
    (hc : ∀ i, 0 ≤ c i) (hv : ∀ i, 0 ≤ v i)
    (t loss : ℝ) (gap : 1 ≤ loss)
    (eq : t * 0 - loss = ∑ i, c i * v i) : False := by
  have h : 0 ≤ ∑ i, c i * v i := sum_nonneg (fun i _ => mul_nonneg (hc i) (hv i))
  linarith

/-- Hit replacement on one pair, for any word bits. -/
theorem pair_bound (a b x y p : ℤ)
    (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hp : p = 0 ∨ p = 1) :
    0 ≤ |a-x| + |b-y| + (a*b-x*y)*p := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hp with rfl | rfl <;> decide

#print axioms completion
#print axioms peel
#print axioms charge
#print axioms omitted
#print axioms diagonal
#print axioms pair_bound
end MixtureResidual
