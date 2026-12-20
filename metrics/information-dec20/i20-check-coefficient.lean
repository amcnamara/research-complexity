import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Work at one fibre with unnormalized reference row weight d.
No lower bound on the conditional reveal probability or output masses. -/
namespace RevealReview
open Finset
variable {ι : Type*} [Fintype ι]

theorem row (d y ξ η : ℝ) (floorD : 1 ≤ 15*d) (hy : 0 ≤ y)
    (reveal : y ≤ 3*d) :
    (ξ + y*η)^2 ≤ d*(30*ξ^2 + 6*y*η^2) := by
  have h := mul_le_mul_of_nonneg_right floorD (sq_nonneg ξ)
  have k := mul_le_mul_of_nonneg_right reveal (mul_nonneg hy (sq_nonneg η))
  linarith only [h, k, sq_nonneg (ξ-y*η)]

theorem fibre (p d y ξ : ι → ℝ) (η : ℝ)
    (hp : ∀ i, 0 ≤ p i) (floorD : ∀ i, 1 ≤ 15*d i)
    (hy : ∀ i, 0 ≤ y i) (reveal : ∀ i, y i ≤ 3*d i)
    (mass : ∑ i, p i * y i = 1) :
    ∑ i, p i * ((ξ i + y i*η)^2 / d i) ≤
      30*(∑ i, p i*(ξ i)^2) + 6*η^2 := by
  have bound (i : ι) : p i * ((ξ i + y i*η)^2 / d i) ≤
      30*(p i*(ξ i)^2) + 6*η^2*(p i*y i) := by
    have hd : 0 < d i := by linarith [floorD i]
    have k := row (d i) (y i) (ξ i) η (floorD i) (hy i) (reveal i)
    have h := (div_le_iff₀ hd).mpr (by rwa [mul_comm (30*(ξ i)^2 + 6*y i*η^2)] :
      (ξ i + y i*η)^2 ≤ (30*(ξ i)^2 + 6*y i*η^2)*d i)
    linarith only [mul_le_mul_of_nonneg_left h (hp i)]
  have z := sum_le_sum (s := univ) (fun i _ => bound i)
  simpa only [sum_add_distrib, ← mul_sum, mass, mul_one] using z

#print axioms RevealReview.fibre
end RevealReview
