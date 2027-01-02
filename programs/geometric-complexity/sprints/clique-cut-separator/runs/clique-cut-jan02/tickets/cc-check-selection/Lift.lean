import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset

namespace SelectionLift
variable {I J W V : Type*} [Fintype I] [Nonempty I]
    [AddCommGroup W] [Module ℝ W] [AddCommGroup V] [Module ℝ V]

/-- The target and all visible data include a coordinate one. Thus every
affine equation or inequality can be expressed by a linear map on W.
The private coordinates of W are not part of the projection. -/
def passes (f : I → W →ₗ[ℝ] ℝ) (g : J → W →ₗ[ℝ] ℝ) (w : W) : Prop :=
  (∀ i, 0 ≤ f i w) ∧ ∀ j, g j w = 0

/-- If each inequality has a competitor with at least the chosen column's
slack, one can assemble an actual lift of the target. For each competitor,
r i is the feasible convex average of the two integer repair points.
This only uses the identity after projection. -/
theorem assemble (f : I → W →ₗ[ℝ] ℝ) (g : J → W →ₗ[ℝ] ℝ) (π : W →ₗ[ℝ] V)
    (Q : V) (p : W) (r z : I → W) (e c b : ℝ)
    (he : 0 ≤ e) (hb : 0 < b) (budget : Fintype.card I * c ≤ e)
    (hp : passes f g p) (hr : ∀ i, passes f g (r i)) (hz : ∀ i, passes f g (z i))
    (beats : ∀ i, f i p ≤ f i (z i))
    (repair : ∀ i, π (r i) = b • Q + c • π p - e • π (z i)) :
    ∃ w : W, π w = Q ∧ passes f g w := by
  let t i := r i + e • z i - c • p
  let d := (Fintype.card I : ℝ) * b
  have hd : 0 < d := mul_pos (Nat.cast_pos.mpr Fintype.card_pos) hb
  have eq (i : I) : π (t i) = b • Q := by
    unfold t
    rw [map_sub, map_add, map_smul, map_smul, repair, sub_add_cancel, add_sub_cancel_right]
  refine ⟨d⁻¹ • ∑ i, t i, ?_, ?_, ?_⟩
  · rw [map_smul, map_sum]
    simp_rw [eq]
    rw [sum_const, card_univ, ← Nat.cast_smul_eq_nsmul ℝ, smul_smul (Fintype.card I : ℝ) b]
    exact inv_smul_smul₀ hd.ne' Q
  · intro i
    rw [map_smul, smul_eq_mul, map_sum]
    apply mul_nonneg (inv_nonneg.mpr hd.le)
    have h₀ : 0 ≤ ∑ j, f i (r j) := sum_nonneg fun j _ => (hr j).1 i
    have h₁ : f i (z i) ≤ ∑ j, f i (z j) :=
      single_le_sum (fun j _ => (hz j).1 i) (mem_univ i)
    have h₂ := mul_le_mul_of_nonneg_left ((beats i).trans h₁) he
    have h₃ := mul_le_mul_of_nonneg_right budget (hp.1 i)
    unfold t
    simp only [map_sub, map_add, map_smul, smul_eq_mul, sum_sub_distrib,
      sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
    linarith
  · intro j
    rw [map_smul, map_sum, sum_eq_zero, smul_zero]
    intro i _
    unfold t
    rw [map_sub, map_add, map_smul, map_smul, (hr i).2 j, (hz i).2 j, hp.2 j]
    simp

#print axioms assemble
end SelectionLift
