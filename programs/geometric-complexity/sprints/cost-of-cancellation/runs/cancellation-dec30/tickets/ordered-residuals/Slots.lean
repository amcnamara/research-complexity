import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedResiduals

/-- Forward substitution and the transposed backward difference.
Here z is a variation of a hinge output, not its nonnegative value.
The array b is padded by zero off the directed dependencies. -/
theorem paired {ι : Type*} (s : Finset ι)
    (a z d q r : ι → ℝ) (b : ι → ι → ℝ)
    (hf : ∀ i ∈ s, d i = a i + ∑ j ∈ s, b i j * z j)
    (hb : ∀ j ∈ s, r j = ∑ i ∈ s, b i j * q i) :
    ∑ i ∈ s, ((r i - q i) * z i + q i * (z i - d i)) =
      -(∑ i ∈ s, q i * a i) := by
  have cross : ∑ j ∈ s, r j * z j = ∑ i ∈ s, q i * (d i - a i) := by
    calc
      _ = ∑ j ∈ s, ∑ i ∈ s, b i j * q i * z j := by
        apply Finset.sum_congr rfl
        intro j hj
        rw [← Finset.sum_mul, hb j hj]
      _ = _ := by
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro i hi
        rw [hf i hi, add_sub_cancel_left, Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j _
        ring
  simp only [sub_mul, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib] at *
  linarith only [cross]

/-- At an open tie both forward entries vanish. On strict branches
only the difference of coefficients in the other slot may survive. -/
theorem split_slots (d z q r : ℝ)
    (h : (z = d ∧ q = r) ∨ (z = 0 ∧ q = 0) ∨ (z = 0 ∧ d = 0)) :
    (z = 0 ∨ r-q = 0) ∧ (z-d = 0 ∨ q = 0) := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2]

#print axioms paired
#print axioms split_slots
end OrderedResiduals
