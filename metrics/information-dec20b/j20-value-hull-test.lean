import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace CycleTest

/-- Integrate a simultaneous interval discrepancy inequality against
the heights of distinct positive superlevel sets. -/
theorem layers {ι : Type*} (s : Finset ι) (h x y : ι → ℝ) (p d : ℝ)
    (hh : ∀ i ∈ s, 0 ≤ h i) (hp : 0 ≤ p)
    (hb : ∀ i ∈ s, x i ≤ p * y i + d)
    (hm : ∑ i ∈ s, h i * y i ≤ 1) :
    ∑ i ∈ s, h i * x i ≤ p + d * ∑ i ∈ s, h i := by
  calc
    ∑ i ∈ s, h i * x i ≤ ∑ i ∈ s, (p * (h i * y i) + d * h i) := by
      apply Finset.sum_le_sum
      intro i hi
      linarith [mul_le_mul_of_nonneg_left (hb i hi) (hh i hi)]
    _ = p * (∑ i ∈ s, h i * y i) + d * ∑ i ∈ s, h i := by
      rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    _ ≤ _ := by linarith [mul_le_mul_of_nonneg_left hm hp]

/-- The same witness works for all mixture weights. -/
theorem mixture {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (u : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ht : ∑ i ∈ s, w i = 1)
    (hb : ∀ i ∈ s, x i ≤ u) :
    ∑ i ∈ s, w i * x i ≤ u := by
  calc
    ∑ i ∈ s, w i * x i ≤ ∑ i ∈ s, w i * u :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hw i hi)
    _ = u := by rw [← Finset.sum_mul, ht, one_mul]

/-- If a correct small/large decision is needed only on two extremes,
either answer in between is accurate for the support estimator.
The sign is positive for a large-support decision. -/
theorem estimator (δ p z : ℝ) (hd : 0 < δ)
    (hp : 0 ≤ p) (hq : p ≤ 1)
    (hz : z = (1-δ)/2 ∨ z = (1+δ)/2)
    (hl : p ≤ δ → z = (1-δ)/2)
    (hh : 1-δ ≤ p → z = (1+δ)/2) :
    |z-p| ≤ (1-δ)/2 := by
  rw [abs_le]
  rcases hz with e | e
  · have h : p < 1-δ := by
      by_contra! hc
      linarith [hh hc]
    constructor <;> linarith
  · have h : δ < p := by
      by_contra! hc
      linarith [hl hc]
    constructor <;> linarith

#print axioms layers
#print axioms mixture
#print axioms estimator
end CycleTest
