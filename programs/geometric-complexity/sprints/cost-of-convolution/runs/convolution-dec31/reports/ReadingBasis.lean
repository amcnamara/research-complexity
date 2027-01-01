import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-! Local estimates for the payment differences at a common output.
The choice of bases and the input rank theorems are separate. -/
namespace ReadingBasis
open Finset
variable {X V E : Type*} [AddCommGroup E] [Module ℝ E]

/- Either correction is the original coordinate minus data depending on
only one side at a time. The mixed difference is unchanged. -/
omit [Module ℝ E] in
theorem mixed (c : X → V → E) (f : X → E) (g : V → E)
    (x y : X) (q r : V) :
    (c x q - f x - g q) - (c y q - f y - g q) -
    (c x r - f x - g r) + (c y r - f y - g r) =
    c x q - c y q - c x r + c y r := by module

theorem affine (S : Finset X) (z : X → E) (f : X → E) (g : E)
    (a : X → ℝ) (h : ∑ x ∈ S, a x = 0) (hf : ∑ x ∈ S, a x • f x = 0) :
    ∑ x ∈ S, a x • (z x - f x - g) = ∑ x ∈ S, a x • z x := by
  simp only [smul_sub, sum_sub_distrib, hf, ← sum_smul, h, zero_smul, sub_zero]

theorem generator_error (S : Finset X) (a err : X → ℝ) (N δ : ℝ)
    (h : ∀ i ∈ S, |a i| ≤ 1) (h' : ∀ i ∈ S, |err i| ≤ 2*N*δ) :
    |∑ i ∈ S, a i * err i| ≤ S.card * (2*N*δ) := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    ∑ i ∈ S, |a i * err i| ≤ ∑ _i ∈ S, (2*N*δ) := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (h i hi)).trans (h' i hi)
    _ = _ := by simp

/-- A base reading dominates the change because the mixture moves each
nonnegative weight by at most half its original value. -/
theorem half (S : Finset X) (c a : X → ℝ) (u : ℝ)
    (hu : 0 ≤ u) (hc : ∀ i ∈ S, 0 ≤ c i) (ha : ∀ i ∈ S, |a i| ≤ 1) :
    |∑ i ∈ S, u * a i * c i| ≤ ∑ i ∈ S, u * c i := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  rw [abs_mul, abs_mul, abs_of_nonneg hu, abs_of_nonneg (hc i hi)]
  exact mul_le_mul_of_nonneg_right (mul_le_of_le_one_right hu (ha i hi)) (hc i hi)

theorem compensation (v Xj qj ρ e : ℝ)
    (hv : 0 < v) (hX : Xj ≤ 1) (hq : -2*ρ ≤ qj) (he : 0 ≤ e)
    (h : 2*e*(1+2*ρ) ≤ v) :
    v/2 ≤ v + e*(qj-Xj) ∧ 0 < v + e*(qj-Xj) := by
  have H : v/2 ≤ v + e*(qj-Xj) := by
    nlinarith [mul_nonneg he (sub_nonneg.mpr hX), mul_nonneg he (sub_nonneg.mpr hq)]
  exact ⟨H, by linarith⟩

#print axioms mixed
#print axioms affine
#print axioms generator_error
#print axioms half
#print axioms compensation
end ReadingBasis
