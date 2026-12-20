import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Tactic.Linarith

namespace GraphGaussian
open Finset

/-- Contribution of an orthonormal neighborhood and the diagonal. -/
theorem neighborhood {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {v : ι → E} (x : E) (hx : ‖x‖ = 1)
    (hv : Orthonormal ℝ v) :
    1 + ∑ i, ‖@inner ℝ E _ (v i) x‖ ^ 2 ≤ 2 := by
  have b := hv.sum_inner_products_le (s := univ) x
  rw [hx] at b
  linarith

/-- A unit Gram matrix with trace-square at most twice its trace must
have effective dimension at least a third of its trace. -/
theorem effective {ι : Type*} [Fintype ι] (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i)
    (second : (∑ i, x i ^ 2) ≤ 2 * ∑ i, x i) :
    (∑ i, x i) ≤ 3 * ∑ i, x i / (1 + x i) := by
  have point (i : ι) : 5*x i - x i^2 ≤ 9 * (x i / (1 + x i)) := by
    rw [← mul_div_assoc, le_div_iff₀ (by linarith [hx i] : 0 < 1 + x i)]
    nlinarith [mul_nonneg (hx i) (sq_nonneg (x i - 2))]
  have total := sum_le_sum (s := univ) (fun i _ => point i)
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum] at total
  linarith

#print axioms neighborhood
#print axioms effective
end GraphGaussian
