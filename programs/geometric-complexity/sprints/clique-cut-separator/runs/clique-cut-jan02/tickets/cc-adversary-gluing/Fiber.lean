import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
namespace ForcedFiber

/-- A choice per constraint dominates the subtracted slack even when
    every other context's choices are included in the sum. -/
theorem covers {ι : Type} (I : Finset ι) (v : ι → ℝ)
    (nonneg : ∀ i ∈ I, 0 ≤ v i) (a : ℝ)
    (h : ∃ i ∈ I, a ≤ v i) : a ≤ ∑ i ∈ I, v i := by
  obtain ⟨i, hi, hle⟩ := h
  exact hle.trans (single_le_sum nonneg hi)

/-- Multiple signed brackets based at the same preimage. -/
theorem positive {ι : Type} (I : Finset ι) (base k : ℝ)
    (t bracket : ι → ℝ)
    (hb : 0 ≤ base) (ht : ∀ i ∈ I, 0 ≤ t i)
    (hp : ∀ i ∈ I, 0 ≤ bracket i)
    (hc : k * ∑ i ∈ I, t i ≤ 1) :
    0 ≤ base + ∑ i ∈ I, t i * (bracket i - k * base) := by
  have h : 0 ≤ (1 - k * ∑ i ∈ I, t i) * base +
      ∑ i ∈ I, t i * bracket i :=
    add_nonneg (mul_nonneg (sub_nonneg.mpr hc) hb)
      (sum_nonneg fun i hi => mul_nonneg (ht i hi) (hp i hi))
  have he : ∑ i ∈ I, t i * (k * base) = (∑ i ∈ I, t i) * (k * base) := by
    rw [sum_mul]
  simp only [mul_sub, sum_sub_distrib, he]
  linarith

/-- The entire affine cube has constant decoded value in each fiber. -/
theorem same {ι : Type} (I : Finset ι) (base : ℝ)
    (d t u : ι → ℝ) (h : ∀ i ∈ I, t i * u i = d i) :
    base + ∑ i ∈ I, (d i + t i * (-u i)) = base := by
  have he : ∑ i ∈ I, (d i + t i * (-u i)) = 0 := by
    refine sum_eq_zero fun i hi => ?_
    rw [mul_neg, h i hi, add_neg_cancel]
  rw [he, add_zero]

/-- Slack nonnegativity on a backward extrapolation. -/
theorem criterion (b mid far : ℝ) (hb : 1 < b) :
    0 ≤ (b * mid - far) / (b - 1) ↔ far ≤ b * mid := by
  rw [le_div_iff₀ (sub_pos.mpr hb), zero_mul, sub_nonneg]

theorem recover (b origin far : ℝ) (hb : 1 < b) :
    (b * ((far + (b-1)*origin)/b) - far) / (b-1) = origin := by
  have hn : b ≠ 0 := by linarith
  have hd : b-1 ≠ 0 := by linarith
  field_simp

/-- Any affine Hamming certificate has this exact deficit at both
    feasible slices, independent of the choice of their preimages. -/
theorem charge (b h d e : ℝ) (hb : 1 < b) :
    b*(h+d/b-e)-(h+d-e) = (b-1)*(h-e) := by
  have hn : b ≠ 0 := by linarith
  field_simp
  ring

/-- If no individual slack is deficient, no nonnegative combination
    can exhibit the strict deficit. -/
theorem detect {ι : Type} (I : Finset ι) (b : ℝ) (w m f : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (h : (∑ i ∈ I, w i * (b * m i - f i)) < 0) :
    ∃ i ∈ I, b * m i < f i := by
  by_contra! hn
  exact (not_lt.mpr (sum_nonneg (fun i hi =>
    mul_nonneg (hw i hi) (sub_nonneg.mpr (hn i hi))))) h

#print axioms covers
#print axioms positive
#print axioms same
#print axioms criterion
#print axioms recover
#print axioms charge
#print axioms detect
end ForcedFiber
