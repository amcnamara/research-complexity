import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Local statements for the sibling-mask dimension count. -/
namespace SiblingCost

open Finset Real

/-- Tangency at frequency 1/t, in natural logarithms. -/
theorem tangent (p t : ℝ) (hp : 0 < p) (ht : 0 < t) :
    p * log p⁻¹ ≤ p * (log t - 1) + 1/t := by
  have h := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (inv_pos.mpr (mul_pos hp ht))) hp.le
  rw [log_inv, log_mul hp.ne' ht.ne'] at h
  have aux : p * ((p*t)⁻¹ - 1) = 1/t - p := by
    field_simp
    ring
  rw [aux] at h
  rw [log_inv]
  linarith

/-- Weighted parent costs aggregated with a single-use budget. -/
theorem over_tree {ι : Type} (s : Finset ι) (freq charge weight : ι → ℝ)
    (b t : ℝ) (ht : 1 ≤ log t) (tpos : 0 < t)
    (bound : ∀ i ∈ s, charge i ≤ freq i * (log t - 1) + weight i / t)
    (one : ∑ i ∈ s, freq i ≤ b) (mass : ∑ i ∈ s, weight i ≤ b*t) :
    ∑ i ∈ s, charge i ≤ b * log t := by
  apply (Finset.sum_le_sum bound).trans
  rw [Finset.sum_add_distrib, ← Finset.sum_mul]
  simp_rw [div_eq_mul_inv, ← Finset.sum_mul]
  rw [← div_eq_mul_inv]
  have h := mul_le_mul_of_nonneg_right one (sub_nonneg.mpr ht)
  have g := (div_le_iff₀ tpos).mpr mass
  linarith

/-- Each coordinate response is recovered from a difference of two mask queries. -/
theorem difference {ι : Type} (s : Finset ι) (c f g : ι → ℝ) (x y : ℝ)
    (a : ∑ i ∈ s, c i * f i = x) (b : ∑ i ∈ s, c i * g i = y) :
    ∑ i ∈ s, c i * (f i - g i) = x - y := by
  simp only [mul_sub, Finset.sum_sub_distrib, a, b]

/-- Charge all occurrences of the selected coefficient supports. -/
theorem coefficients {ι : Type} (s : Finset ι) (r size : ι → ℝ) (K d : ℝ)
    (cover : d ≤ ∑ i ∈ s, r i)
    (rank : ∀ i ∈ s, r i ≤ size i * K) :
    d ≤ (∑ i ∈ s, size i) * K := by
  rw [Finset.sum_mul]
  exact cover.trans (Finset.sum_le_sum rank)

#print axioms tangent
#print axioms over_tree
#print axioms difference
#print axioms coefficients
end SiblingCost
