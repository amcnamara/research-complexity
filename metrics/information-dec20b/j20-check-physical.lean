import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PhysicalCheck
open Finset

/-- A conditional convolution at a point, indexed by intervals and by
    points within them. No independence across field coordinates is used. -/
theorem intervalCap {I J : Type*} [Fintype I] [Fintype J]
    (p q : I → J → ℝ) (peak : I → ℝ) (bound : ℝ)
    (hq : ∀ i j, 0 ≤ q i j)
    (hm : ∀ i, ∑ j, q i j ≤ bound)
    (hp : ∀ i j, p i j ≤ peak i) (hn : ∀ i, 0 ≤ peak i) :
    ∑ i, ∑ j, p i j * q i j ≤ (∑ i, peak i)*bound := by
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  calc
    _ ≤ ∑ j, peak i * q i j := sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_right (hp i j) (hq i j)
    _ ≤ peak i * bound := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (hm i) (hn i)

/-- Moment inversion keeps its fixed point despite additive simulation
    and rounding errors recurring in each update. -/
theorem iteration (x y e b : ℝ) (h : x ≤ b + 2*e)
    (step : y ≤ x/2+e) : y ≤ b/2 + 2*e := by linarith

/-- Integrated lower curvature on the tilt crosses the initial drift
    before the endpoint. -/
theorem recenter (m mean final k : ℝ) (hm : 0 < m)
    (h : mean ≤ m/23) (hk : 8/23 < k)
    (hd : final ≤ mean - k*m/8) : final < 0 := by
  linarith [mul_lt_mul_of_pos_right hk hm]

#print axioms intervalCap
#print axioms iteration
#print axioms recenter
end PhysicalCheck
