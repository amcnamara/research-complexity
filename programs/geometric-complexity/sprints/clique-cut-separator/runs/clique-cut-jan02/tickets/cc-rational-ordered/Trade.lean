import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedPools
open Finset

/-- On any pair reading the two swaps cancel the sum of all other
    incident changes. r is the target and b the sum over other labels. -/
theorem isolate (r b p q t : ℝ) (ht : t*q = p) :
    (r + p*b) - t*(q*b) = r := by
  rw [← mul_assoc, ht]
  ring

variable {I J K : Type*} [Fintype I] [Fintype J]

/-- A family of routes between coordinates has the indicated mean cost
    independently of the two endpoints. Aggregate correction kills every
    bias of sum zero. The diagonal routes have zero net transfer. -/
theorem correct (w : I → ℝ) (a : I → J → ℝ) (err target : J → ℝ)
    (route : I → J → J → ℝ) (c : ℝ)
    (unit : ∑ _ : J, c = 1)
    (base : ∀ j, ∑ i, w i * a i j = target j + err j)
    (zero : ∑ j, err j = 0)
    (paid : ∀ j k, ∑ i, w i * route i j k = c)
    (j : J) :
    ∑ i, w i * (a i j - ∑ k, route i j k * (err j - err k)) = target j := by
  simp_rw [mul_sub, sum_sub_distrib]
  simp_rw [mul_sub, sum_sub_distrib]
  rw [base]
  have term (v : J → ℝ) :
      ∑ i, w i * (∑ k, route i j k * v k) = ∑ k, c * v k := by
    simp_rw [mul_sum, ← mul_assoc]
    rw [sum_comm]
    simp_rw [← sum_mul, paid]
  rw [term (fun _ => err j), term err, ← sum_mul, unit, ← mul_sum, zero]
  ring

/-- If all signed changes combined use at most the reserved fraction
    of each baseline atom, each label keeps its guaranteed frequency. -/
theorem protect (p delta : K → ℝ) (slot : Finset K) (reserve u : ℝ)
    (bound : ∀ x, |delta x| ≤ reserve * p x)
    (floorBound : 1/2 ≤ (1-reserve)*u)
    (before : ∑ x ∈ slot, p x = u) :
    1/2 ≤ ∑ x ∈ slot, (p x + delta x) := by
  rw [← before, mul_sum] at floorBound
  apply le_trans floorBound
  apply sum_le_sum
  intro x _
  linarith [(abs_le.mp (bound x)).1]

#print axioms isolate
#print axioms correct
#print axioms protect
end OrderedPools
