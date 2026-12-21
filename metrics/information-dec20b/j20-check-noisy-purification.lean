import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace NoisyCheck

/-- Change from the original cat-bit c to the corrected bit c+g. -/
theorem catPhase (b c h g : ZMod 2) :
    c * (b + h) = (c + g) * (b + h) + g * (b + h) := by
  have htwo : (2 : ZMod 2) = 0 := by decide
  calc
    _ = c * (b + h) + 2 * (g * (b + h)) := by rw [htwo, zero_mul, add_zero]
    _ = _ := by ring

/-- Separate a common phase from the input-dependent sign. -/
theorem logicalPhase {ι : Type*} (s : Finset ι) (b : ZMod 2) (g h : ι → ZMod 2) :
    (∑ i ∈ s, g i * (b + h i)) =
    (∑ i ∈ s, g i) * b + ∑ i ∈ s, g i * h i := by
  simp only [mul_add, Finset.sum_add_distrib, Finset.sum_mul]

#print axioms catPhase
#print axioms logicalPhase
end NoisyCheck
