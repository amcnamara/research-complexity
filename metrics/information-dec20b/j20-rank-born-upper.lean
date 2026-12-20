import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace BornUpper

/-- Scalar induction for the partial coefficient sums. -/
theorem coefficientStep (prev total : ℝ) (h0 : 0 ≤ prev) (h1 : prev ≤ 1)
    (recurrence : total ≤ (1 + prev^2)/2) : total ≤ 1 := by
  nlinarith only [recurrence, mul_nonneg (sub_nonneg.mpr h1)
    (add_nonneg zero_le_one h0)]

/-- The scalar tail estimate after cancelling coefficients in (4).
    The indices are the pairs (i,j) with i+j>K. -/
theorem rootTail {ι : Type} (T : Finset ι) (c : ι → ℝ) (e : ι → ℕ) (K : ℕ)
    (mass : ∑ i ∈ T, c i ≤ 1) (pos : ∀ i ∈ T, 0 ≤ c i)
    (degree : ∀ i ∈ T, K+1 ≤ e i) (s p y : ℝ) (hs : 0 ≤ s) (hu : s ≤ 1/2)
    (hp : 1/2 ≤ p) (hy : 0 ≤ y)
    (identity : p^2 - y^2 = ∑ i ∈ T, c i * s^(e i)) :
    0 ≤ p-y ∧ p-y ≤ (1/2)^K := by
  have he : 0 ≤ p^2-y^2 := by
    rw [identity]
    exact Finset.sum_nonneg fun i hi => mul_nonneg (pos i hi) (pow_nonneg hs _)
  have hdiff : 0 ≤ p-y := by
    by_contra! hn
    nlinarith only [he, mul_neg_of_neg_of_pos hn
      (show 0 < p+y by linarith only [hp, hy])]
  have ht : p^2-y^2 ≤ (1/2)^(K+1) := by
    rw [identity]
    calc
      _ ≤ ∑ i ∈ T, c i * (1/2)^(K+1) := by
        apply Finset.sum_le_sum
        intro i hi
        apply mul_le_mul_of_nonneg_left _ (pos i hi)
        exact (pow_le_pow_of_le_one hs (by linarith only [hu]) (degree i hi)).trans
          (pow_le_pow_left₀ hs hu _)
      _ ≤ _ := by
        rw [← Finset.sum_mul]
        exact mul_le_of_le_one_left (pow_nonneg (by norm_num) _) mass
  rw [pow_succ (1/2 : ℝ) K] at ht
  refine ⟨hdiff, ?_⟩
  have hz : 0 ≤ p+y-1/2 := by linarith only [hp, hy]
  nlinarith only [ht, mul_nonneg hdiff hz]

/-- Pointwise contribution of the event in (7) after the KL estimates. -/
theorem klBudget (η N r t : ℝ) (hp : 0 ≤ η) (hu : η ≤ 1)
    (hn : 1 ≤ N) (hr : 1 ≤ r) (ht : t ≤ r) :
    6*η + 2*η*N*t + 8*η + 16*η^2 ≤ 32*N*r*η := by
  have a := mul_le_mul_of_nonneg_right hn (show 0 ≤ r by linarith)
  have b := mul_le_mul_of_nonneg_left ht (show 0 ≤ N by linarith)
  nlinarith only [mul_le_mul_of_nonneg_left (show 1 ≤ N*r by linarith) hp,
    mul_le_mul_of_nonneg_left b hp, mul_le_mul_of_nonneg_left hu hp,
    mul_nonneg hp (show 0 ≤ N*r by linarith)]

#print axioms coefficientStep
#print axioms rootTail
#print axioms klBudget
end BornUpper
