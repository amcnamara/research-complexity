import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DecoderCheck

/-- Extend the scalar probe from a finite spanning list. The same
relation controls jumps at arbitrary unseen parameters. -/
theorem extendProbe {ι : Type*} (s : Finset ι) (a b l : ι → ℝ)
    (d f g : ℝ) (hg : g = ∑ i ∈ s, a i * l i)
    (hrelation : |f - ∑ i ∈ s, a i * b i| ≤ d + ∑ i ∈ s, |a i|)
    (hnet : ∀ i ∈ s, |b i - l i| ≤ 5/4)
    (hcost : (∑ i ∈ s, |a i|) ≤ 8*d/7) :
    |f-g| ≤ 25*d/7 := by
  have hsub : |(∑ i ∈ s, a i * b i) - g| ≤ (∑ i ∈ s, |a i|) * (5/4) := by
    rw [hg, ← Finset.sum_sub_distrib, Finset.sum_mul]
    apply le_trans (Finset.abs_sum_le_sum_abs _ _)
    apply Finset.sum_le_sum
    intro i hi
    rw [← mul_sub, abs_mul]
    exact mul_le_mul_of_nonneg_left (hnet i hi) (abs_nonneg _)
  linarith [abs_sub_le f (∑ i ∈ s, a i * b i) g]

/-- Worst case for weighted final aggregation, with explicit charge
for discrepancy of the decoded input's norm. -/
theorem finalMix (e d dnew diff aggregate : ℝ)
    (hn : dnew ≤ e+d) (hc : diff ≤ 34*(e+d+dnew))
    (ha : aggregate ≤ diff + d) :
    aggregate ≤ 68*e + 69*d := by
  linarith

#print axioms extendProbe
#print axioms finalMix
end DecoderCheck
