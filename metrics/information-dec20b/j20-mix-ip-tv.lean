import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace IPDistance
open Finset

/-- One positive likelihood ratio pays no more than its range plus one in TV. -/
theorem spike (p q M : ℝ) (hp : 0 < p) (hq : 0 < q) (hl : Real.log (p/q) ≤ M)
    (h : q ≤ p) : p * Real.log (p/q) ≤ (p-q) * (1+M) := by
  have ha := Real.log_le_sub_one_of_pos (div_pos hp hq)
  have hb : q * Real.log (p/q) ≤ p-q := by
    calc
      _ ≤ q * (p/q - 1) := mul_le_mul_of_nonneg_left ha hq.le
      _ = p-q := by rw [mul_sub, mul_div_cancel₀ p hq.ne', mul_one]
  nlinarith [mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr h)]

/-- Changing weights can only cost the total change before normalization. -/
theorem normalize {ι : Type*} [Fintype ι] (p q : ι → ℝ) (a b : ℝ)
    (hb : 0 < b) (h : ∀ i, 0 ≤ q i) (hs : ∑ i, q i = b)
    (hp : ∑ i, p i = a) :
    (∑ i, |p i - (a/b)*q i|) ≤ 2 * ∑ i, |p i - q i| := by
  have h1 : |a-b| ≤ ∑ i, |p i - q i| := by
    rw [← hp, ← hs, ← sum_sub_distrib]
    exact abs_sum_le_sum_abs _ _
  calc
    _ ≤ ∑ i, (|p i - q i| + |1-a/b| * q i) := by
      apply sum_le_sum
      intro i _
      rw [show p i - a/b*q i = (p i - q i) + (1-a/b)*q i by ring]
      simpa only [abs_mul, abs_of_nonneg (h i)] using
        abs_add_le (p i - q i) ((1-a/b)*q i)
    _ = (∑ i, |p i - q i|) + |a-b| := by
      rw [sum_add_distrib, ← mul_sum, hs]
      congr 1
      have h2 := abs_mul (1-a/b) b
      rw [abs_of_pos hb, sub_mul, div_mul_cancel₀ a hb.ne', one_mul, abs_sub_comm] at h2
      exact h2.symm
    _ ≤ _ := by linarith

/-- Center the sign by the product of the two induced marginals. -/
theorem centering (s r c t : ℝ) (h : 2+t ≠ 0) :
    (2+s)/(2+t) - (2+r)/(2+t)*((2+c)/(2+t)) =
    (s-r-c+t)/(2+t) - (r-t)*(c-t)/(2+t)^2 := by
  field_simp
  ring

#print axioms spike
#print axioms normalize
#print axioms centering
end IPDistance
