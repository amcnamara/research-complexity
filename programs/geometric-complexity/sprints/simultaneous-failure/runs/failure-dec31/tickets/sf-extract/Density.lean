import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Quantile clipping and signed tests for one physical panel. -/
namespace PanelDensity
open Finset

variable {I : Type*} [Fintype I]

private theorem difference (p v x : I → ℝ) (δ T : ℝ)
    (hp : ∑ i, p i = 1) (hv : ∑ i, v i = 1) :
    (∑ i, p i * x i) - ((1+δ) * (∑ i, v i * min (x i) T) - δ*T) =
    ∑ i, (p i * (x i - T) - (1+δ)*v i * (min (x i) T - T)) := by
  simp_rw [mul_sub, mul_assoc (1+δ), sum_sub_distrib, ← mul_sum, ← sum_mul]
  rw [hp, hv]
  ring

/-- Any disjoint distribution of density at most 1 + δ obeys the bound. -/
theorem clipped_lower (p v x : I → ℝ) (δ T : ℝ)
    (hp : ∑ i, p i = 1) (hv : ∑ i, v i = 1)
    (hd : ∀ i, 0 ≤ p i ∧ p i ≤ (1+δ)*v i) :
    (1+δ) * (∑ i, v i * min (x i) T) - δ*T ≤ ∑ i, p i * x i := by
  rw [← sub_nonneg, difference p v x δ T hp hv]
  refine sum_nonneg (fun i _ => ?_)
  rcases le_total (x i) T with h|h
  · rw [min_eq_left h]
    exact sub_nonneg.mpr (mul_le_mul_of_nonpos_right (hd i).2 (sub_nonpos.mpr h))
  · rw [min_eq_right h, sub_self, mul_zero, sub_zero]
    exact mul_nonneg (hd i).1 (sub_nonneg.mpr h)

/-- Saturate below the threshold, use no mass above it, and split ties freely. -/
theorem clipped_exact (p v x : I → ℝ) (δ T : ℝ)
    (hp : ∑ i, p i = 1) (hv : ∑ i, v i = 1)
    (below : ∀ i, x i < T → p i = (1+δ)*v i)
    (above : ∀ i, T < x i → p i = 0) :
    (∑ i, p i * x i) = (1+δ) * (∑ i, v i * min (x i) T) - δ*T := by
  rw [← sub_eq_zero, difference p v x δ T hp hv]
  refine sum_eq_zero (fun i _ => ?_)
  rcases lt_trichotomy (x i) T with h|h|h
  · rw [min_eq_left h.le, below i h, sub_self]
  · simp [h]
  · simp [above i h, min_eq_right h.le]

/-- All entries have been divided by the positive threshold. -/
theorem clipped_gap {m h d δ : ℝ} (he : 0 < δ) (hd : 0 ≤ d)
    (hm : m = (1+δ)*h - δ) (hh : h ≤ 1) (hs : (19:ℝ)*d < 10*m) :
    δ < (1+δ)*h ∧ 19*d < 10*h := by
  constructor
  · linarith
  · nlinarith [mul_nonneg he.le (sub_nonneg.mpr hh)]

/-- The same dominated split passes each nonnegative test and each label. -/
theorem test {p q v : I → ℝ}
    (h : 10 * (∑ i, p i * v i) ≤ 19 * (∑ i, q i * v i)) :
    0 ≤ ∑ i, ((19*q i - 10*p i)/9) * v i := by
  simp_rw [div_mul_eq_mul_div, sub_mul, mul_assoc, ← Finset.sum_div,
    Finset.sum_sub_distrib, ← Finset.mul_sum]
  linarith

/-- The unused nonnegative row mass goes to the distinct origin column. -/
theorem row {p q : I → ℝ} {r π : ℝ}
    (hp : ∑ i, p i = r) (hq : ∑ i, q i = r) :
    (∑ i, (19*q i - 10*p i)/9) + (π-r) = π := by
  rw [← Finset.sum_div, sum_sub_distrib, ← mul_sum, ← mul_sum, hp, hq]
  ring

/-- At disjointness the value is one, while the single-hit part vanishes. -/
theorem promise (p q H : I → ℝ)
    (h₀ : ∀ i, p i * H i = p i) (h₁ : ∀ i, q i * H i = 0) :
    -(∑ i, ((19*q i - 10*p i)/9) * H i) = 10/9 * ∑ i, p i := by
  rw [← sum_neg_distrib, mul_sum]
  refine sum_congr rfl (fun i _ => ?_)
  rw [div_mul_eq_mul_div, sub_mul, mul_assoc, mul_assoc, h₀, h₁]
  ring

#print axioms clipped_lower
#print axioms clipped_exact
#print axioms clipped_gap
#print axioms test
#print axioms row
#print axioms promise
end PanelDensity
