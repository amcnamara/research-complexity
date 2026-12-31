import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Algebra for the simultaneous restriction test. The geometric selection of
    the rows and the genericity argument for mixtures are separate premises. -/

namespace MatrixPayments

open Finset
noncomputable section

variable {I B : Type} [Fintype I] [Fintype B]

/-- A deletion supported on a zero set of the chosen translation can only
    decrease the signed gain if it is put back into the sum. -/
theorem surviving (v s z : I → ℝ) (J : Finset I) (hv : ∀ i, 0 ≤ v i)
    (hz : ∀ i, 0 ≤ z i) (zero : ∀ i, i ∉ J → s i = 0) :
    ∑ i, v i * (s i - z i) ≤ ∑ i ∈ J, v i * (s i - z i) := by
  classical
  rw [← sum_add_sum_compl J (fun i => v i * (s i - z i))]
  refine add_le_of_nonpos_right (sum_nonpos ?_)
  intro i hi
  rw [zero i (mem_compl.mp hi), zero_sub]
  exact mul_nonpos_of_nonneg_of_nonpos (hv i) (neg_nonpos.mpr (hz i))

/-- On the varying slots of a retained list, any nonvanishing common scaling
    preserves all independence witnessed by differences of its columns. -/
theorem independent {A : Type} (v : B → I → ℝ) (z : A → I → ℝ) (scale : I → ℝ)
    (live : ∀ i, (∃ a b, z a i ≠ z b i) → scale i ≠ 0)
    (readings : ∀ c : B → ℝ,
      (∀ a b, ∑ j, c j * (∑ i, v j i * (z a i - z b i)) = 0) →
      ∀ j, c j = 0)
    (c : B → ℝ)
    (h : ∀ i, (∃ a b, z a i ≠ z b i) →
      ∑ j, c j * (v j i * scale i) = 0) : ∀ j, c j = 0 := by
  apply readings c
  intro a b
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  apply sum_eq_zero
  intro i _
  rw [← sum_mul]
  by_cases hij : z a i = z b i
  · rw [hij, sub_self, mul_zero]
  · have varies : ∃ a b, z a i ≠ z b i := ⟨a, b, hij⟩
    have e := h i varies
    simp_rw [← mul_assoc, ← sum_mul] at e
    exact mul_eq_zero_of_left ((mul_eq_zero.mp e).resolve_right (live i varies)) _

#print axioms surviving
#print axioms independent

end
end MatrixPayments
