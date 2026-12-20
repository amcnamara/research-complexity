import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace AmplitudeReview
open scoped RealInnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- Already projected later cuts may be arbitrary. Add the tail of
the original vector once, without any commutation assumption. -/
theorem projection (v u : H) (K : H →ₗ[ℝ] H)
    (orth : ∀ x y, ⟪x-K x, K y⟫ = 0) :
    ‖v-K u‖^2 ≤ ‖v-K v‖^2 + ‖v-u‖^2 := by
  have split (x y : H) : ‖x-K y‖^2 = ‖x-K x‖^2 + ‖K (x-y)‖^2 := by
    have h := norm_add_sq_real (x-K x) (K (x-y))
    rw [orth, mul_zero, add_zero] at h
    rw [← h, map_sub, sub_add_sub_cancel]
  have norm := split (v-u) 0
  simp only [map_zero, sub_zero] at norm
  rw [split]
  linarith only [norm, sq_nonneg ‖v-u-K (v-u)‖]

open Finset
theorem backwards (v : H) (K : ℕ → H →ₗ[ℝ] H) (u : ℕ → H)
    (orth : ∀ i x y, ⟪x-K i x, K i y⟫ = 0)
    (init : u 0 = v) (step : ∀ i, u (i+1) = K i (u i)) (n : ℕ) :
    ‖v-u n‖^2 ≤ ∑ i ∈ range n, ‖v-K i v‖^2 := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    rw [step, sum_range_succ, add_comm]
    exact (projection v (u n) (K n) (orth n)).trans (add_le_add_left ih _)

#print axioms projection
#print axioms backwards
end AmplitudeReview
