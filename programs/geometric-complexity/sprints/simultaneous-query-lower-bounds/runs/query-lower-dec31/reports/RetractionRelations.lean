import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RetractionRelations

open Finset

/-- Charge the scalar basis outside a threshold by the probability there.
    'ratio' is monotonicity of (1 - 2^(-m))/m in cross-multiplied form. -/
theorem basis_price (a k missing full high : ℝ) (ha : 0 ≤ a)
    (ratio : k * full ≤ a * missing) (h : missing ≤ high) :
    k * full ≤ a * high :=
  ratio.trans (mul_le_mul_of_nonneg_left h ha)

/-- Positive weights and saturated average imply saturation on every label. -/
theorem tight {I : Type*} [Fintype I] (w h p : I → ℝ) (b : ℝ)
    (positive : ∀ i, 0 < w i) (cap : ∀ i, h i ≤ b * p i)
    (floor : b * (∑ i, w i * p i) ≤ ∑ i, w i * h i) :
    ∀ i, h i = b * p i := by
  intro i
  refine le_antisymm (cap i) ?_
  by_contra! bad
  have lt : (∑ j, w j * h j) < ∑ j, w j * (b * p j) := by
    exact sum_lt_sum (fun j _ => mul_le_mul_of_nonneg_left (cap j) (positive j).le)
      ⟨i, mem_univ i, mul_lt_mul_of_pos_left bad (positive i)⟩
  simp_rw [show ∀ j, w j * (b * p j) = b * (w j * p j) from fun j => by ring,
    ← mul_sum] at lt
  exact (not_lt_of_ge floor) lt

/-- The killed members of J must supply the missing quotient rank. -/
theorem cut {I : Type*} [Fintype I] (p hits : I → ℝ) (n u v : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (dim : ∀ i, u ≤ v + (n - hits i)) :
    (∑ i, p i * hits i) ≤ n - u + v := by
  calc
    _ ≤ ∑ i, p i * (n - u + v) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (by linarith [dim i]) (hp i)
    _ = _ := by rw [← sum_mul, one, one_mul]

/-- A large separation costs ordinary linear relations. -/
theorem nullity (b c s d k : ℝ)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (compare : c ≤ b)
    (information : b ≤ d + 1) (price : d ≤ c * s) (cover : b * s ≤ d + k) :
    (b - 1) * (b - c) ≤ c * k := by
  calc
    _ ≤ d * (b-c) := mul_le_mul_of_nonneg_right (by linarith) (sub_nonneg.mpr compare)
    _ ≤ c * k := by
      have h₁ := mul_le_mul_of_nonneg_left price hb
      have h₂ := mul_le_mul_of_nonneg_left cover hc
      nlinarith

/-- Each hit gives a relation involving many other labels in a light family. -/
theorem circuit {I : Type*} [Fintype I] (p : I → ℝ) (b : ℝ)
    (hb : 0 ≤ b) (light : ∀ i, b * p i ≤ 1)
    (mass : (1:ℝ)/2 ≤ ∑ i, p i) :
    b/2 ≤ (Fintype.card I : ℝ) := by
  have h : (∑ i, b * p i) ≤ ∑ _i : I, (1:ℝ) :=
    sum_le_sum fun i _ => light i
  rw [← mul_sum] at h
  simp only [sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  linarith [mul_le_mul_of_nonneg_left mass hb]

#print axioms basis_price
#print axioms tight
#print axioms cut
#print axioms nullity
#print axioms circuit

end RetractionRelations
