import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

/-! Bounds for a sum of projected indicator columns and uniqueness of an insertion.
    The two inputs to distinct_insertions have already had their common added
    coordinates removed. -/
namespace MenuInsertion

open Finset
open scoped InnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

theorem energy {I : Type*} (s : Finset I) (v : I → H) (cap : ℝ)
    (row : ∀ i ∈ s, (∑ j ∈ s, |⟪v i, v j⟫_ℝ|) ≤ cap) :
    ‖∑ i ∈ s, v i‖ ^ 2 ≤ (s.card : ℝ) * cap := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  have h : ∀ i ∈ s, ⟪v i, ∑ j ∈ s, v j⟫_ℝ ≤ cap := by
    intro i hi
    rw [inner_sum]
    exact le_trans (sum_le_sum (fun j _ => le_abs_self _)) (row i hi)
  simpa [nsmul_eq_mul] using sum_le_sum h

/-- If two nearby vectors have the same value after disjoint insertions,
    their difference cannot have integral squared norm at least one. -/
theorem distinct_insertions (P : H →ₗ[ℝ] H) (x y u v : H)
    (same : x + u = y + v) (disjoint : ⟪u, v⟫_ℝ = 0)
    (apart : 1 ≤ ‖u-v‖ ^ 2)
    (hu : ‖P u‖ ^ 2 ≤ ‖u‖ ^ 2 / 32) (hv : ‖P v‖ ^ 2 ≤ ‖v‖ ^ 2 / 32)
    (hx : ‖x-P x‖ ≤ 1/8) (hy : ‖y-P y‖ ≤ 1/8) :
    False := by
  have d : u - v = y - x := by
    calc
      _ = (x + u) - (x + v) := by abel
      _ = _ := by rw [same]; abel
  have orth : ‖u-v‖ ^ 2 = ‖u‖ ^ 2 + ‖v‖ ^ 2 := by
    rw [norm_sub_sq_real, disjoint]
    simp
  have res : u - v - P (u - v) = (y-P y) - (x-P x) := by
    rw [d, map_sub]
    abel
  have small : ‖u - v - P (u - v)‖ ≤ 1/4 := by
    rw [res]
    linarith only [norm_sub_le (y-P y) (x-P x), hx, hy]
  have grow : ‖u-v‖ ≤ 1/4 + (‖P u‖ + ‖P v‖) := by
    calc
      _ = ‖(u-v-P (u-v)) + P (u-v)‖ := by rw [sub_add_cancel]
      _ ≤ _ := le_trans (norm_add_le _ _) (add_le_add small
        (by rw [map_sub]; exact norm_sub_le _ _))
  have sq : (‖P u‖ + ‖P v‖) ^ 2 ≤ ‖u-v‖ ^ 2 / 16 := by
    nlinarith only [orth, hu, hv, sq_nonneg (‖P u‖ - ‖P v‖)]
  have large : 1 ≤ ‖u-v‖ := by
    nlinarith only [apart, norm_nonneg (u-v)]
  have greater : ‖u-v‖ / 2 ≤ ‖P u‖ + ‖P v‖ := by linarith only [large, grow]
  nlinarith only [sq, apart, mul_self_le_mul_self (by linarith only [large]) greater]

#print axioms energy
#print axioms distinct_insertions
end MenuInsertion
