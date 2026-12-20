import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Spacing
open Finset

/-- The index ranges over (first active block, first word) pairs.
u is target diagonal mass, v generated diagonal mass, q generated
first-word mass and t the trace of the corresponding decoding effect. -/
theorem firstActive {ι : Type*} [Fintype ι] (u v q t : ι → ℝ) (A : ℝ)
    (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i)
    (hq : ∀ i, 0 ≤ q i) (ht : ∀ i, 0 ≤ t i)
    (decode : ∀ i, v i ≤ q i * t i)
    (mass : ∑ i, q i ≤ 1) (trace : ∑ i, u i * t i ≤ A) :
    (∑ i, min (u i) (v i)) ^ 2 ≤ A := by
  have h (i : ι) : min (u i) (v i) ≤ Real.sqrt (q i) * Real.sqrt (u i * t i) := by
    have m : min (u i) (v i) ^ 2 ≤ q i * (u i * t i) := by
      rw [sq, mul_left_comm (q i)]
      exact mul_le_mul (min_le_left _ _) ((min_le_right _ _).trans (decode i))
        (le_min (hu i) (hv i)) (hu i)
    rw [← Real.sqrt_mul (hq i)]
    exact (Real.le_sqrt_of_sq_le m)
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun i => Real.sqrt (q i))
    (fun i => Real.sqrt (u i*t i))
  simp only [Real.sq_sqrt (hq _), Real.sq_sqrt (mul_nonneg (hu _) (ht _))] at cs
  apply le_trans _ (cs.trans ((mul_le_mul_of_nonneg_right mass
    (sum_nonneg fun i _ => mul_nonneg (hu i) (ht i))).trans (by simpa using trace)))
  exact pow_le_pow_left₀ (sum_nonneg fun i _ => le_min (hu i) (hv i))
    (sum_le_sum fun i _ => h i) 2

/-- The selected parity of windows carries at least half the budget. -/
theorem windows (a b k : ℝ) (h : k < a+b) : k/2 < max a b := by
  linarith [le_max_left a b, le_max_right a b]

#print axioms firstActive
#print axioms windows
end Spacing
