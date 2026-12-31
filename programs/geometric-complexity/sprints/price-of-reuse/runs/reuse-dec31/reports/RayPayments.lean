import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counting a multiplier direction once. The projection estimate is an input. -/
namespace RayPayments

open Finset

/-- Clipping at a demand and distributing it within one group. -/
theorem two_slots (u v q : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hq : 0 ≤ q) (cap : q ≤ u + v) :
    0 ≤ min q u ∧ min q u ≤ u ∧
    0 ≤ q - min q u ∧ q - min q u ≤ v ∧ min q u + (q - min q u) = q := by
  refine ⟨le_min hq hu, min_le_right _ _, sub_nonneg.mpr (min_le_left _ _), ?_, by ring⟩
  exact sub_le_comm.mp (le_min (by linarith) (by linarith))

/-- A large assigned total must reach at least one original inequality. -/
theorem original_row {ι : Type} (s : Finset ι) (w : ι → ℝ) (target : ℝ)
    (big : (s.card : ℝ) * target < ∑ i ∈ s, w i) :
    ∃ i ∈ s, target < w i := by
  by_contra! h
  have lim : ∑ i ∈ s, w i ≤ ∑ _i ∈ s, target := Finset.sum_le_sum h
  exact (not_le.mpr big) (by simpa using lim)

/-- A cut on one list of directions, with arbitrary nonnegative loads. -/
theorem cut {ι κ : Type} (P : Finset ι) (H : Finset κ) (f : ι → κ → ℝ)
    (u : ℝ) (pos : 0 ≤ u) (row : ∀ p ∈ P, u ≤ ∑ g ∈ H, f p g) :
    ((P.card : ℝ) * u)^2 ≤ (H.card : ℝ) * ∑ g ∈ H, (∑ p ∈ P, f p g)^2 := by
  have h : (P.card : ℝ) * u ≤ ∑ g ∈ H, (1 : ℝ) * ∑ p ∈ P, f p g := by
    simp only [one_mul]
    rw [Finset.sum_comm]
    simpa using Finset.sum_le_sum row
  apply (pow_le_pow_left₀ (mul_nonneg (Nat.cast_nonneg _) pos) h 2).trans
  simpa using (Finset.sum_mul_sq_le_sq_mul_sq H (fun _ => (1 : ℝ))
    (fun g => ∑ p ∈ P, f p g))

/-- Two equal left factors eliminate arbitrary opposite perturbations before costing. -/
theorem split (b z v : ℝ) :
    b * (z / 2 + v) + b * (z / 2 - v) = b * z := by ring

/-- The total variation objective is bounded by the product of squared norms. -/
theorem compare {ι : Type} (s : Finset ι) (a d : ι → ℝ) :
    (∑ i ∈ s, |a i| * d i)^2 ≤
      (∑ i ∈ s, (a i)^2) * ∑ i ∈ s, (d i)^2 := by
  simpa only [sq_abs] using
    Finset.sum_mul_sq_le_sq_mul_sq s (fun i => |a i|) d

#print axioms two_slots
#print axioms original_row
#print axioms cut
#print axioms split
#print axioms compare
end RayPayments
