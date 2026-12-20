import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace NoisyPilot
open Finset

/-- Given the recorded noisy letters, count errors on reported sites
where the guess matches. Bad mass p means enough correctable mismatches. -/
theorem mismatch {q p lower : ℝ} (hq : 0 ≤ q)
    (hmean : (31:ℝ)/32*(q/2) ≤ lower) (hupper : lower ≤ p+q/5) :
    q/4 ≤ p := by linarith

/-- Each factor of the outgoing-to-incoming ratio, after clearing denominators. -/
theorem factor {q r t : ℝ} (hq : 0 < q) (h : q ≤ 1/16)
    (hr' : r ≤ q/16) (ht : 0 ≤ t) (ht' : t ≤ r) :
    2*q*(1/32 + r-t) ≤ (1-q)*(q/5-t) := by
  nlinarith [mul_nonneg hq.le (sub_nonneg.mpr hr'),
    mul_nonneg hq.le (sub_nonneg.mpr h), mul_nonneg hq.le ht]

/-- Each source has at least a exits. Each image has at most b entrances.
The likelihood increases by a factor w on each directed move. -/
theorem charge {ι : Type*} (s : Finset ι) (mass good : ι → ℝ)
    (edge : ι → ι → ℝ) (a b w : ℝ)
    (hw : 0 ≤ w) (hp : ∀ i ∈ s, 0 ≤ mass i)
    (total : ∑ i ∈ s, mass i = 1)
    (rows : ∀ i ∈ s, a*good i ≤ ∑ j ∈ s, edge i j)
    (cols : ∀ j ∈ s, ∑ i ∈ s, edge i j ≤ b)
    (ratio : ∀ i ∈ s, ∀ j ∈ s, (w*mass i)*edge i j ≤ mass j*edge i j) :
    w*a*(∑ i ∈ s, mass i*good i) ≤ b := by
  calc
    _ = ∑ i ∈ s, (w*mass i)*(a*good i) := by
      rw [mul_sum]
      exact sum_congr rfl fun i _ => by ring
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, (w*mass i)*edge i j := by
      apply sum_le_sum
      intro i hi
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (rows i hi) (mul_nonneg hw (hp i hi))
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, mass j*edge i j :=
      sum_le_sum fun i hi => sum_le_sum fun j hj => ratio i hi j hj
    _ = ∑ j ∈ s, mass j * (∑ i ∈ s, edge i j) := by
      rw [sum_comm]
      exact sum_congr rfl fun j _ => (mul_sum _ _ _).symm
    _ ≤ ∑ j ∈ s, mass j*b :=
      sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (cols j hj) (hp j hj)
    _ = b := by rw [← sum_mul, total, one_mul]

#print axioms mismatch
#print axioms factor
#print axioms charge
end NoisyPilot
