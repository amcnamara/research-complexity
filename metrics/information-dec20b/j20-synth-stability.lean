import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ChannelStability

/-- Rescaling each deviation along its ray preserves a common center
after inverse rescaling and normalizing the weights. One output at a time. -/
theorem radial {ι : Type*} (s : Finset ι) (w a v : ι → ℝ)
    (ha : ∀ i ∈ s, a i ≠ 0) (hc : ∑ i ∈ s, w i * v i = 0)
    (b : ℝ) :
    ∑ i ∈ s, (b * (w i / a i)) * (a i * v i) = 0 := by
  calc
    _ = ∑ i ∈ s, b * (w i * v i) := by
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [mul_assoc, ← mul_assoc (w i / a i), div_mul_cancel₀ _ (ha i hi)]
    _ = 0 := by rw [← Finset.mul_sum, hc, mul_zero]

/-- With the third tight row the only null direction is zero. -/
theorem full (x y z : ℝ) (a : 3*x+y+2*z=0) (b : x+3*y+2*z=0)
    (c : 3*x+2*y+z=0) : x=0 ∧ y=0 ∧ z=0 := by
  exact ⟨by linarith, by linarith, by linarith⟩

/-- No maximizing prior producing the uniform center uses that third row. -/
theorem weights (x y z : ℝ) (a : x+y+z=1) (b : 2*x+2*y+z=2)
    (c : 3*x+y+3*z=2) : x=1/2 ∧ y=1/2 ∧ z=0 := by
  exact ⟨by linarith, by linarith, by linarith⟩

#print axioms radial
#print axioms full
#print axioms weights
end ChannelStability
