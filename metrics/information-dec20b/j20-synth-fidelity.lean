import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixFidelity

/-- The denominator is the uniform average over the very same basis
whose coefficients represent this history. Only an absolute cap is used. -/
theorem envelope {ι : Type*} (b : Finset ι) (a v : ι → ℝ)
    (hn : ∀ i ∈ b, 0 ≤ v i) (ha : ∀ i ∈ b, a i ≤ 1) :
    ∑ i ∈ b, a i * v i ≤ ∑ i ∈ b, v i := by
  apply Finset.sum_le_sum
  intro i hi
  exact mul_le_of_le_one_left (hn i hi) (ha i hi)

/-- Normalized unit-history variation from fidelity after the envelope
and Cauchy-Schwarz. All inactive futures have already been discarded. -/
theorem transfer {ι : Type*} (s : Finset ι) (z d : ι → ℝ)
    (m δ : ℝ) (hd : ∀ i ∈ s, 0 < d i)
    (he : ∀ i ∈ s, |z i| ≤ m * d i)
    (hf : δ ≤ ∑ i ∈ s, (z i)^2 / d i)
    (hp : 0 < δ) (hc : δ*m ≤ 1) :
    δ^2 ≤ ∑ i ∈ s, |z i| := by
  have hu : δ ≤ m * ∑ i ∈ s, |z i| := by
    apply le_trans hf
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    apply (div_le_iff₀ (hd i hi)).2
    calc
      (z i)^2 = |z i| * |z i| := by rw [← sq, sq_abs]
      _ ≤ (m*d i)*|z i| := mul_le_mul_of_nonneg_right (he i hi) (abs_nonneg _)
      _ = m * |z i| * d i := by ring
  rw [sq]
  apply le_trans (mul_le_mul_of_nonneg_left hu hp.le)
  rw [← mul_assoc]
  exact mul_le_of_le_one_left (Finset.sum_nonneg fun _ _ => abs_nonneg _) hc

/-- Summing all single row exchanges in a maximum-volume set. -/
theorem leverage (m r u : ℝ) (hr : 0 < r) (hm : 2*r ≤ m)
    (he : (m-r)*(1+u)+u ≤ m) : u ≤ 1 := by
  by_contra! h
  nlinarith [mul_pos (show 0 < m-r by linarith) (show 0 < u-1 by linarith)]

#print axioms envelope
#print axioms transfer
#print axioms leverage
end SuffixFidelity
