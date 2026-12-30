import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedSlack

/-- Each row of B describes one input of some gate. The scalar a is
the linear term in the original price. Redistribution of signed mass
gives an exact expression for the error at a feasible multiplier. -/
theorem gateBalance {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (h c : ι → ℝ) (a p : κ → ℝ) (B : κ → ι → ℝ)
    (out : κ → ℝ)
    (mass : (∑ k ∈ t, p k * out k) =
      ∑ i ∈ s, (c i + ∑ k ∈ t, B k i * p k) * h i) :
    (∑ i ∈ s, c i*h i) - (∑ k ∈ t, p k*a k) =
      ∑ k ∈ t, p k * (out k - (a k + ∑ i ∈ s, B k i*h i)) := by
  have swap : (∑ i ∈ s, (∑ k ∈ t, B k i * p k) * h i) =
      ∑ k ∈ t, p k * (∑ i ∈ s, B k i*h i) := by
    simp only [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro k _
    apply Finset.sum_congr rfl
    intro i _
    ring
  simp only [add_mul, Finset.sum_add_distrib] at mass
  rw [swap] at mass
  simp only [mul_sub, mul_add, Finset.sum_sub_distrib, Finset.sum_add_distrib]
  rw [mass]
  ring

/-- In the backward recurrence downstream terms are bounded in
absolute value by the budget c - 1. -/
theorem gateMass (c influence : ℝ) (hi : |influence| ≤ c - 1) :
    1 ≤ c + influence ∧ c + influence ≤ 2*c - 1 := by
  obtain ⟨lo, up⟩ := abs_le.mp hi
  constructor <;> linarith

/-- Positive total mass at a gate suffices even when one input has
zero mass. No strict comparison of the two inputs is needed. -/
theorem exactGate (v x y p q : ℝ) (hx : x ≤ v) (hy : y ≤ v)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (mass : 1 ≤ p + q)
    (zero : p*(v-x)+q*(v-y) = 0) : v = max x y := by
  have bound : max x y ≤ v := max_le hx hy
  have left := mul_le_mul_of_nonneg_left (sub_le_sub_left (le_max_left x y) v) hp
  have right := mul_le_mul_of_nonneg_left (sub_le_sub_left (le_max_right x y) v) hq
  have lower := mul_le_mul_of_nonneg_right mass (sub_nonneg.mpr bound)
  apply le_antisymm _ bound
  linarith only [left, right, lower, zero]

#print axioms gateBalance
#print axioms gateMass
#print axioms exactGate

end PairedSlack
