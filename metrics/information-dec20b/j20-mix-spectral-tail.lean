import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpectralTail

theorem maskedMoment (a b : ℝ) :
    ((a+b)/2)^2 + ((a-b)/2)^2 = (a^2+b^2)/2 := by ring

theorem cutModes {ι : Type*} (s : Finset ι) (c u v e : ι → ℝ) :
    (∑ i ∈ s, c i*u i*v i) - (∑ i ∈ s, c i*(u i + e i)*v i) =
      -∑ i ∈ s, c i*e i*v i := by
  rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem roundedVariance {ι Ω : Type*} (s : Finset ι) (w : Finset Ω)
    (a : ι → ℝ) (p : Ω → ℝ) (e : ι → Ω → ℝ) (δ : ℝ)
    (diag : ∀ i ∈ s, (∑ z ∈ w, p z * (e i z * e i z)) ≤ δ^2)
    (cross : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → (∑ z ∈ w, p z * (e i z * e j z)) = 0) :
    (∑ z ∈ w, p z * (∑ i ∈ s, a i * e i z)^2) ≤ δ^2 * ∑ i ∈ s, (a i)^2 := by
  simp only [pow_two, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro i hi
  rw [Finset.sum_comm]
  have ident (j : ι) :
      (∑ z ∈ w, p z * (a j * e j z * (a i * e i z))) =
        a i * a j * ∑ z ∈ w, p z * (e i z * e j z) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro z _
    ring
  simp_rw [ident]
  rw [Finset.sum_eq_single_of_mem i hi]
  · rw [mul_comm (δ*δ), ← pow_two δ]
    exact mul_le_mul_of_nonneg_left (diag i hi) (mul_self_nonneg _)
  · intro j hj hji
    rw [cross i hi j hj hji, mul_zero]

#print axioms maskedMoment
#print axioms cutModes
#print axioms roundedVariance
end SpectralTail
