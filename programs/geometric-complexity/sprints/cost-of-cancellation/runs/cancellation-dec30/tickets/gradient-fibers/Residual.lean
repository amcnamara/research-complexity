import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Same-gradient comparisons. Matrices are zero off the directed edges.
The two recurrence hypotheses are the only network inputs to the adjoint identity. -/
namespace GradientFibers

theorem residual_sum {ι : Type*} (s : Finset ι)
    (B : ι → ι → ℝ) (b d e c r : ι → ℝ)
    (forward : ∀ i ∈ s, d i = e i + b i * ∑ j ∈ s, B i j * d j)
    (backward : ∀ j ∈ s, r j = c j + ∑ i ∈ s, B i j * b i * r i) :
    ∑ j ∈ s, c j * d j = ∑ i ∈ s, r i * e i := by
  have h : ∑ j ∈ s, (r j - c j) * d j = ∑ i ∈ s, r i * (d i - e i) := by
    calc
      _ = ∑ j ∈ s, ∑ i ∈ s, B i j * b i * r i * d j := by
          apply Finset.sum_congr rfl
          intro j hj
          rw [← Finset.sum_mul, backward j hj, add_sub_cancel_left]
      _ = _ := by
          rw [Finset.sum_comm]
          apply Finset.sum_congr rfl
          intro i hi
          have hd : d i - e i = b i * ∑ j ∈ s, B i j * d j := by
            linarith only [forward i hi]
          rw [hd, Finset.mul_sum, Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro j _
          ring
  simp only [sub_mul, mul_sub, Finset.sum_sub_distrib] at h
  linarith only [h]

/-- A zero residual sum forces agreement on every strict rival test when
all nonpositive positions already agree. Negating r gives the other sign. -/
theorem one_sign {ι : Type*} (s : Finset ι) (e r : ι → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ e i)
    (fixed : ∀ i ∈ s, r i ≤ 0 → e i = 0)
    (cancel : ∑ i ∈ s, r i * e i = 0) :
    ∀ i ∈ s, e i = 0 := by
  have products : ∀ i ∈ s, 0 ≤ r i * e i := by
    intro i hi
    rcases le_total (r i) 0 with h | h
    · rw [fixed i hi h, mul_zero]
    · exact mul_nonneg h (nonneg i hi)
  intro i hi
  rcases le_or_gt (r i) 0 with h | h
  · exact fixed i hi h
  · have hz := (Finset.sum_eq_zero_iff_of_nonneg products).mp cancel i hi
    exact (mul_eq_zero.mp hz).resolve_left h.ne'

#print axioms residual_sum
#print axioms one_sign
end GradientFibers
