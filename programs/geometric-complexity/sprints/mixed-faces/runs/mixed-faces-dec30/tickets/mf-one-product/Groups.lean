import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedProduct
open Module Finset

variable {I U Y : Type*} [AddCommGroup U] [Module ℝ U] [FiniteDimensional ℝ U]
    [AddCommGroup Y] [Module ℝ Y] [FiniteDimensional ℝ Y]

lemma sumBound (A : I → Submodule ℝ Y) (s : Finset I) :
    finrank ℝ (s.sup A : Submodule ℝ Y) ≤ ∑ i ∈ s, finrank ℝ (A i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [sup_insert, sum_insert hi]
    exact le_trans (Submodule.finrank_add_le_finrank_add_finrank _ _)
      (Nat.add_le_add_left ih _)

/-- Apply with U the tensor space of a single activation pattern,
T the restricted projection and B the common image of the bad directions. -/
theorem patternLoss (T : U →ₗ[ℝ] Y) (m n h : ℕ) (B : Submodule ℝ Y)
    (A : I → Submodule ℝ Y) (s : Finset I)
    (size : finrank ℝ U = m * n) (kill : finrank ℝ (LinearMap.ker T) ≤ h)
    (bad : finrank ℝ B ≤ h) (cover : LinearMap.range T ≤ B ⊔ s.sup A) :
    m * n ≤ 2 * h + ∑ i ∈ s, finrank ℝ (A i) := by
  have rank := T.finrank_range_add_finrank_ker
  have incl := Submodule.finrank_mono cover
  have union := Submodule.finrank_add_le_finrank_add_finrank B (s.sup A)
  have groups := sumBound A s
  omega

/-- Charge a good group in (26), taking h as its binary entropy,
r as its image rank and v as the partner weights. -/
theorem groupPrice (s : Finset I) (a m h r : ℝ) (b v : I → ℝ)
    (ha : 0 ≤ a) (hh : 0 ≤ h) (hsq : h^2 ≤ 9 * a)
    (hpartner : ∀ i ∈ s, v i ^ 2 ≤ 9 * b i)
    (rank : r ≤ (s.card : ℝ)) (charge : m ≤ 2 * ∑ i ∈ s, v i) :
    a * r + m * h ≤ ∑ i ∈ s, 10 * (a + b i) := by
  calc
    _ ≤ a * s.card + (2 * ∑ i ∈ s, v i) * h :=
      add_le_add (mul_le_mul_of_nonneg_left rank ha)
        (mul_le_mul_of_nonneg_right charge hh)
    _ = ∑ i ∈ s, (a + 2 * v i * h) := by
      rw [sum_add_distrib, sum_const, ← sum_mul, ← mul_sum, nsmul_eq_mul]
      ring
    _ ≤ _ := by
      refine sum_le_sum ?_
      intro i hi
      nlinarith [hpartner i hi, sq_nonneg (h - v i), sq_nonneg (v i)]

#print axioms sumBound
#print axioms patternLoss
#print axioms groupPrice

end MixedProduct
