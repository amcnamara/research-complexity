import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Reverse splitting for a pair of support functions.
The direct terms `a` are the gate inputs evaluated at one price.
The branch index K may in particular be Bool. -/

namespace BoxFlows
open Finset

variable {I K : Type*} [Fintype I] [Fintype K]

/-- Contribution of one later gate to the current total. -/
theorem later (b p : K → ℝ) (T C : ℝ) (hc : 0 ≤ C) (hp : ∀ k, 0 ≤ p k)
    (hb : ∀ k, |b k| ≤ C) (ht : (∑ k, p k) ≤ 2*T) :
    |∑ k, b k * p k| ≤ 2*T*C := by
  calc
    _ ≤ ∑ k, |b k * p k| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ k, p k * C := by
      apply sum_le_sum
      intro k _
      rw [abs_mul, abs_of_nonneg (hp k), mul_comm]
      exact mul_le_mul_of_nonneg_left (hb k) (hp k)
    _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right ht hc

/-- Enough reserve for both lifts. The perturbation `e` is zero or the
coefficient in the output. The index set runs over the later gates. -/
theorem capacity (a c : I → ℝ) (e t : ℝ)
    (reserve : 1+|e|+(∑ i, c i) ≤ t) (ha : ∀ i, |a i| ≤ c i) :
    1 ≤ t+e+(∑ i, a i) ∧ t+e+(∑ i, a i) ≤ 2*t := by
  have h : |∑ i, a i| ≤ ∑ i, c i :=
    (abs_sum_le_sum_abs _ _).trans (sum_le_sum (fun i _ => ha i))
  constructor
  · linarith only [reserve, (abs_le.mp h).1, neg_le_abs e]
  · linarith only [reserve, (abs_le.mp h).2, le_abs_self e]

/-- A fixed split `p` can be paired with every input. No argmax is used
in the identity, so the column need only specify the projected point. -/
theorem telescope (b : I → K → I → ℝ) (a p : I → K → ℝ) (h t : I → ℝ)
    (balance : ∀ i, (∑ k, p i k) = t i + ∑ j, ∑ k, b j k i * p j k) :
    (∑ j, ∑ k, (h j - (a j k + ∑ i, b j k i * h i)) * p j k) =
      (∑ i, h i * t i) - ∑ j, ∑ k, a j k * p j k := by
  have cross : (∑ j, ∑ k, (∑ i, b j k i * h i) * p j k) =
      ∑ i, h i * (∑ j, ∑ k, b j k i * p j k) := by
    simp only [sum_mul, mul_sum]
    rw [sum_comm (f := fun i j => ∑ k, h i * (b j k i * p j k))]
    apply sum_congr rfl
    intro j _
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro k _
    ring
  have main : (∑ j, ∑ k, h j * p j k) =
      (∑ i, h i * t i) + ∑ i, h i * (∑ j, ∑ k, b j k i * p j k) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    rw [← mul_sum, balance, mul_add]
  simp only [sub_mul, add_mul, sum_sub_distrib, sum_add_distrib]
  rw [main, cross]
  ring

#print axioms later
#print axioms capacity
#print axioms telescope

end BoxFlows
