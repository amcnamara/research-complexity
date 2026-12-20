import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ChargedDirection

/-- Small affinity under a reference localizes the charged norm law
outside the region of bounded likelihood ratio. -/
theorem smallOutside {ι : Type*} (s : Finset ι) (r p : ι → ℝ)
    {t h : ℝ} (ht : 0 ≤ t) (hr : ∀ i ∈ s, 0 ≤ r i)
    (hp : ∀ i ∈ s, 0 ≤ p i)
    (hA : ∑ i ∈ s, p i*r i ≤ h) :
    ∑ i ∈ s.filter (fun i => p i < t*r i), (p i)^2 ≤ t*h := by
  classical
  calc
    _ ≤ ∑ i ∈ s.filter (fun i => p i < t*r i), t*(p i*r i) := by
      apply Finset.sum_le_sum
      intro i hi
      obtain ⟨hs,lt⟩ := Finset.mem_filter.mp hi
      nlinarith [mul_le_mul_of_nonneg_left lt.le (hp i hs)]
    _ ≤ ∑ i ∈ s, t*(p i*r i) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
      intro i hi _
      exact mul_nonneg ht (mul_nonneg (hp i hi) (hr i hi))
    _ ≤ _ := by rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left hA ht

/-- Per-word conditional TV charge before summing over the marginal. -/
theorem bitCharge (a b c d q : ℝ) (hq : 0 ≤ q) (hl : q ≤ 1)
    (hc : c = (c+d)*q) :
    |a - (a+b)*q| ≤ |a-c| + |b-d| := by
  rw [abs_le]
  constructor <;> nlinarith [mul_nonneg (sub_nonneg.mpr hl) (abs_nonneg (a-c)),
    mul_nonneg hq (abs_nonneg (b-d)), mul_le_mul_of_nonneg_right (le_abs_self (a-c)) (sub_nonneg.mpr hl),
    mul_le_mul_of_nonneg_right (neg_le_abs (a-c)) (sub_nonneg.mpr hl),
    mul_le_mul_of_nonneg_right (le_abs_self (b-d)) hq,
    mul_le_mul_of_nonneg_right (neg_le_abs (b-d)) hq, abs_nonneg (a-c), abs_nonneg (b-d)]

#print axioms smallOutside
#print axioms bitCharge
end ChargedDirection
