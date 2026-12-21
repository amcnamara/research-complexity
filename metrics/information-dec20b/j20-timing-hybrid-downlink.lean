import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
namespace HybridDownlink

-- At fixed Gaussian direction, charge every possible private assignment
-- on the public path to the same menu penalties.
theorem path {ι : Type*} (s : Finset ι) (d B : ℝ) (c R l : ι → ℝ)
    (hd : 0 ≤ d) (cap : ∑ i ∈ s, l i ≤ B)
    (each : ∀ i ∈ s, c i ≤ 4*d*(R i + 2*l i)) :
    ∑ i ∈ s, c i ≤ 4*d*((∑ i ∈ s, R i) + 2*B) := by
  calc
    _ ≤ ∑ i ∈ s, 4*d*(R i + 2*l i) := sum_le_sum each
    _ = 4*d*((∑ i ∈ s, R i) + 2*∑ i ∈ s, l i) := by
      rw [← mul_sum, sum_add_distrib, ← mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (by linarith)

-- Radial second moment d, Urysohn followed by Jensen, and the menu bound.
theorem radius (d b w E : ℝ) (hd : 0 < d) (hb : 0 ≤ b)
    (jensen : d*w^2 ≤ E) (width : E ≤ d+4*d*(2+2*b)) :
    w^2 ≤ 9*(1+b) := by
  apply le_of_mul_le_mul_left _ hd
  nlinarith [mul_nonneg hd.le hb]

-- A threshold lower bound with half the cube uncovered.
theorem threshold (q t p : ℝ) (ht : 0 ≤ t)
    (small : p ≤ 1/2) (tail : (1-p)*t ≤ q) : t/2 ≤ q := by
  nlinarith

-- Rescaled mean of the public and individually rounded sign responses.
theorem rounding (c0 q e D L a : ℝ) (hD : D ≠ 0) (hL : L ≠ 0) (ha : a ≠ 0) :
    c0 + (8*D/a)*(a*q/(8*D)) + (4*L/a)*(a/4*(e/L)) = c0+q+e := by
  field_simp
  ring

#print axioms path
#print axioms radius
#print axioms threshold
#print axioms rounding
end HybridDownlink
