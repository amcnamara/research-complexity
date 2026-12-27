import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Flux through the zero set. Both transforms below use unnormalised sums. -/
namespace ResidualFlux
open Finset

variable {Z U K : Type} [Fintype Z] [Fintype U] [Fintype K]

omit [Fintype Z] in
/-- Diagonal action on the signed expansion of the indicator of the zero set.
The weight on a character is the number of coordinates changing its sign. -/
theorem diagonal (flip : U → Z → Z) (χ : K → Z → ℝ) (wt : K → ℝ)
    (eigen : ∀ a z, ∑ u, (χ a (flip u z) - χ a z) = -2 * wt a * χ a z)
    (b : K → ℝ) (g : Z → ℝ) (expansion : ∀ z, g z = ∑ a, b a * χ a z)
    (z : Z) :
    ∑ u, (g (flip u z) - g z) = ∑ a, -2 * wt a * b a * χ a z := by
  simp_rw [expansion, ← sum_sub_distrib, ← mul_sub]
  rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  rw [← mul_sum, eigen]
  ring

/-- Sum over all defects on the list before applying the second-moment bound.
The hypotheses hold for g the indicator of the zero set of the density f. -/
theorem flux (flip : U → Z → Z) (χ : K → Z → ℝ) (wt : K → ℝ)
    (eigen : ∀ a z, ∑ u, (χ a (flip u z) - χ a z) = -2 * wt a * χ a z)
    (b : K → ℝ) (g : Z → ℝ) (expansion : ∀ z, g z = ∑ a, b a * χ a z)
    (f : Z → ℝ) (disjoint : ∀ z, f z * g z = 0) :
    ∑ u, ∑ z, f z * g (flip u z) =
    -2 * ∑ a, (wt a * ∑ z, f z * χ a z) * b a := by
  calc
    _ = ∑ z, f z * ∑ u, (g (flip u z) - g z) := by
      rw [sum_comm]
      refine sum_congr rfl fun z _ => ?_
      simp_rw [mul_sum, mul_sub, disjoint, sub_zero]
    _ = _ := by
      simp_rw [diagonal flip χ wt eigen b g expansion, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun a _ => ?_
      rw [sum_mul, mul_sum]
      exact sum_congr rfl fun z _ => by ring

/-- The bound is on a combined array of mask and frequency indices.
Take a = sqrt(mask probability) times the weighted row coefficient,
b = sqrt(mask probability) times the coefficient of the zero indicator. -/
theorem moment (a b : K → ℝ) (p C : ℝ)
    (row : ∑ k, a k ^ 2 ≤ C * p * (1 - p))
    (zero : ∑ k, b k ^ 2 ≤ 1 - p) :
    (-2 * ∑ k, a k * b k)^2 ≤ 4 * C * p * (1 - p)^2 := by
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset K) a b
  have na := sum_nonneg (s := (univ : Finset K)) (fun k _ => sq_nonneg (a k))
  have nb := sum_nonneg (s := (univ : Finset K)) (fun k _ => sq_nonneg (b k))
  have h := cs.trans (mul_le_mul row zero nb (na.trans row))
  nlinarith only [h]

#print axioms diagonal
#print axioms flux
#print axioms moment
end ResidualFlux
