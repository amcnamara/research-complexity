import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PanelCheck
open Finset

/-- Integrate a successful test under independent flag patterns.
    Beta is the conditional success threshold. -/
theorem flags {I : Type*} [Fintype I] (p f g : I → ℝ) (beta : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hf : ∀ i, f i ≤ beta + g i)
    (ht : 2*beta ≤ ∑ i, p i * f i) :
    beta ≤ ∑ i, p i * g i := by
  have h := sum_le_sum (s := univ)
    (fun i _ => mul_le_mul_of_nonneg_left (hf i) (hp i))
  simp only [mul_add, sum_add_distrib, ← sum_mul, hn] at h
  linarith

/-- Both the price and the omitted energy of a deterministic threshold
    on square roots of the mask-weighted site energies. -/
theorem panel {I : Type*} [Fintype I] (v : I → ℝ) (a : ℝ)
    (hv : ∀ i, 0 ≤ v i) (ha : 0 ≤ a) :
    a * ((univ.filter fun i => a < v i).card : ℝ) ≤ ∑ i, v i ∧
    (∑ i ∈ univ.filter (fun i => v i ≤ a), (v i)^2) ≤ a * ∑ i, v i := by
  constructor
  · rw [mul_comm, ← nsmul_eq_mul, ← sum_const]
    apply le_trans (b := ∑ i ∈ univ.filter (fun i => a < v i), v i)
    · exact sum_le_sum fun i hi => (mem_filter.mp hi).2.le
    · exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun i _ _ => hv i)
  · rw [mul_sum]
    apply le_trans (b := ∑ i ∈ univ.filter (fun i => v i ≤ a), a*v i)
    · apply sum_le_sum
      intro i hi
      rw [sq]
      exact mul_le_mul_of_nonneg_right (mem_filter.mp hi).2 (hv i)
    · exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun i _ _ => mul_nonneg ha (hv i))

/-- For fixed signs and panel, mix forced parity with the pivot costs
    twice the reference pivot row. -/
theorem pivot (q r h : ℝ) : (q * ((1+h)/2)) * (2*r) = q*r*(1+h) := by ring

#print axioms flags
#print axioms panel
#print axioms pivot
end PanelCheck
