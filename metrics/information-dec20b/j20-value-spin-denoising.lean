import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpinDenoising
open Finset

theorem cap (v d c k j : ℝ) (hv : 0 ≤ v) (hd : 0 ≤ d) (hc : 0 ≤ c)
    (hdk : d ≤ k) (hkj : k ≤ j) :
    |min v c - d| ≤ |min v j - d| +
      (if c < k then k else 0) + (if j < v then c else 0) := by
  have hlow := le_abs_self (min v j - d)
  have hhigh := neg_le_abs (min v j - d)
  have hmin := le_min hv hc
  have hmin' := min_le_right v c
  have hm := min_le_left v c
  apply abs_le.mpr
  constructor
  · split <;> split <;> rcases le_total v c with hv'|hv'
    all_goals first
      | rw [min_eq_left hv']; linarith [min_le_left v j, abs_nonneg (min v j - d)]
      | rw [min_eq_right hv']; linarith [abs_nonneg (min v j - d)]
  · split <;> split
    all_goals first
      | linarith [abs_nonneg (min v j - d)]
      | rw [min_eq_left (show v ≤ j by linarith)] at hlow ⊢; linarith

theorem hermiteOverlap (g : ℝ) :
    (g^3-3*g)/6 = g*(g^2-1)/2 - g^3/3 := by ring

theorem normalization {ι : Type} (s : Finset ι) (b : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ b i) (hpos : 0 < ∑ i ∈ s, b i) :
    ∑ i ∈ s, |b i / (∑ j ∈ s, b j) - b i| = |1 - ∑ j ∈ s, b j| := by
  let z := ∑ j ∈ s, b j
  calc
    _ = ∑ i ∈ s, b i * |1/z-1| := by
      refine sum_congr rfl fun i hi => ?_
      change |b i / z - b i| = _
      rw [show b i / z - b i = b i * (1/z-1) by rw [mul_sub, mul_one_div, mul_one],
        abs_mul, abs_of_nonneg (h i hi)]
    _ = _ := by
      rw [← sum_mul]
      change z * |1/z-1| = |1-z|
      have hz : 0 < z := hpos
      have he := abs_mul z (1/z-1)
      rw [abs_of_pos hz, mul_sub, mul_one_div, div_self hz.ne', mul_one] at he
      exact he.symm

theorem meanRisk (b d total proxy avg : ℝ)
    (h : total ≤ (b+proxy+avg)/2) (hbd : b ≤ d+proxy) :
    total ≤ proxy+(d+avg)/2 := by linarith

#print axioms cap
#print axioms hermiteOverlap
#print axioms normalization
#print axioms meanRisk
end SpinDenoising
