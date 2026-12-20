import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CappedFrame

/-- Jensen for the resolvent on one vertex's size-biased spectrum.
Integrating in u yields the log determinant bound. -/
theorem vertex {ι : Type*} [Fintype ι] (w x : ι → ℝ) (u : ℝ)
    (hu : 0 ≤ u) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ i, w i = 1) :
    1 / (1 + u * ∑ i, w i * x i) ≤ ∑ i, w i / (1 + u * x i) := by
  let a := 1 + u * ∑ i, w i * x i
  have ha : 0 < a := by
    exact add_pos_of_pos_of_nonneg zero_lt_one
      (mul_nonneg hu (Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hx i)))
  have ht : ∑ i, (2 * a * w i - (w i + u * (w i * x i))) = a := by
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, hs]
    unfold a
    ring
  have hb : a ≤ a^2 * ∑ i, w i / (1 + u * x i) := by
    rw [Finset.mul_sum]
    apply ht.symm.le.trans
    exact Finset.sum_le_sum fun i _ => by
      have h : 0 < 1 + u * x i :=
        add_pos_of_pos_of_nonneg zero_lt_one (mul_nonneg hu (hx i))
      rw [← mul_div_assoc, le_div_iff₀ h]
      linarith only [mul_nonneg (hw i) (sq_nonneg (a - (1 + u*x i)))]
  apply (div_le_iff₀ ha).2
  apply le_of_mul_le_mul_left _ ha
  linarith only [hb]

#print axioms vertex
end CappedFrame
