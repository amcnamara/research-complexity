import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ContinuousWalls

/-- The masses below, above and at an integer median. The balancing
value does not require splitting a tied observation into two atoms. -/
theorem balanceMedian (low high tied : ℝ) (ht : 0 < tied)
    (hl : low ≤ high + tied) (hh : high ≤ low + tied) :
    ∃ t : ℝ, -1 ≤ t ∧ t ≤ 1 ∧ -low + high + t * tied = 0 := by
  refine ⟨(low-high)/tied, (le_div_iff₀ ht).mpr ?_,
    (div_le_iff₀ ht).mpr ?_, ?_⟩
  · linarith
  · linarith
  · rw [div_mul_cancel₀ _ (ne_of_gt ht)]
    linarith

/-- At one fixed past in the grid argument, the conditional covariance
pays for the mean distance in levels. The total mass can be arbitrary. -/
theorem medianCovariance {ι : Type*} (s : Finset ι)
    (mass z x sign : ι → ℝ) (m base gap : ℝ)
    (pos : ∀ i ∈ s, 0 ≤ mass i)
    (centered : ∑ i ∈ s, mass i * sign i = 0)
    (low : ∀ i ∈ s, z i < m →
      sign i = -1 ∧ gap * (m - z i) ≤ base - x i)
    (equal : ∀ i ∈ s, z i = m → x i = base)
    (high : ∀ i ∈ s, m < z i →
      sign i = 1 ∧ gap * (z i - m) ≤ x i - base) :
    gap * (∑ i ∈ s, mass i * |z i - m|) ≤
      ∑ i ∈ s, mass i * sign i * x i := by
  have cancel : (∑ i ∈ s, mass i * sign i * base) = 0 := by
    rw [← Finset.sum_mul, centered, zero_mul]
  rw [← sub_zero (∑ i ∈ s, mass i * sign i * x i), ← cancel,
    ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have h : gap * |z i - m| ≤ sign i * (x i - base) := by
    rcases lt_trichotomy (z i) m with h | h | h
    · obtain ⟨h₁, h₂⟩ := low i hi h
      rw [abs_of_neg (sub_neg.mpr h), h₁]
      linarith
    · rw [equal i hi h, h, sub_self, sub_self, abs_zero, mul_zero, mul_zero]
    · obtain ⟨h₁, h₂⟩ := high i hi h
      rw [abs_of_pos (sub_pos.mpr h), h₁, one_mul]
      exact h₂
  rw [← mul_sub, mul_assoc, mul_left_comm gap]
  exact mul_le_mul_of_nonneg_left h (pos i hi)

#print axioms balanceMedian
#print axioms medianCovariance

end ContinuousWalls
