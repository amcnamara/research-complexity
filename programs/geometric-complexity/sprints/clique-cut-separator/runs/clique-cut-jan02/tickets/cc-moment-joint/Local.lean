import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalHits
open Finset

-- Evaluation in the product basis at a point attaining the maximum.
theorem evaluation (s : Finset ℕ) (c b : ℕ → ℝ) (mean K : ℝ)
    (hK : ∑ i ∈ s, b i ^ 2 ≤ K) (hpos : 0 ≤ ∑ i ∈ s, c i * b i)
    (hsq : ∑ i ∈ s, c i ^ 2 ≤ (∑ i ∈ s, c i * b i) * mean)
    (hm : 0 ≤ mean) :
    ∑ i ∈ s, c i * b i ≤ K * mean := by
  have h := sum_mul_sq_le_sq_mul_sq s c b
  have hb : 0 ≤ ∑ i ∈ s, b i ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
  have hx := h.trans (mul_le_mul hsq hK hb (mul_nonneg hpos hm))
  by_contra! bad
  have gt := mul_lt_mul_of_pos_left bad (lt_of_le_of_lt
    (mul_nonneg (hb.trans hK) hm) bad)
  nlinarith only [hx, gt]

-- The exceptional set may be different for every term.
theorem keep (s : Finset ℕ) (p w bad : ℕ → ℝ) (K : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hb : ∀ i ∈ s, 0 ≤ bad i)
    (hmax : ∀ i ∈ s, w i ≤ K * (∑ j ∈ s, p j * w j))
    (htail : (∑ i ∈ s, p i * bad i) * K ≤ 1/2) :
    (∑ i ∈ s, p i * w i)/2 ≤ ∑ i ∈ s, (p i * w i - p i * bad i * w i) := by
  have hm : 0 ≤ ∑ j ∈ s, p j * w j :=
    sum_nonneg fun j hj => mul_nonneg (hp j hj) (hw j hj)
  have h := sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_left (hmax i hi) (mul_nonneg (hp i hi) (hb i hi))
  rw [← sum_mul, ← mul_assoc] at h
  rw [sum_sub_distrib]
  linarith only [h, mul_le_mul_of_nonneg_right htail hm]

-- Bridge to p=0. The gap times the slope coefficient is at most one half.
theorem extend (M U a b : ℝ) (hm : 0 ≤ M) (hab : a*b ≤ 1/2)
    (hg : M ≤ U + a*(b*M)) : M ≤ 2*U := by
  linarith only [hg, mul_le_mul_of_nonneg_right hab hm]

theorem onBad (s : Finset ℕ) (a b : ℕ → ℝ) (g : ℝ)
    (hg : 1 ≤ g) :
    ∑ i ∈ s, a i ^ 2 ≤ 2*g*(∑ i ∈ s, b i ^ 2) +
      2*(∑ i ∈ s, (a i - b i)^2) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  linarith [sq_nonneg (a i - 2*b i), mul_nonneg (sub_nonneg.mpr hg) (sq_nonneg (b i))]

#print axioms evaluation
#print axioms keep
#print axioms extend
#print axioms onBad
end LocalHits
