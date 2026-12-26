import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring

namespace StationaryWindows
open Finset

/-- A finite partition may distinguish individual failed words. Only the
    target marginal on the number of successes needs to be binomial.
    a is the contribution to affinity, c the squared conditional affinity. -/
theorem fullLaw {ι : Type} (S : Finset ι) (n : ℕ)
    (p v : ℝ) (P Q a c : ι → ℝ) (s : ι → ℕ)
    (hp : ∀ i ∈ S, 0 ≤ P i) (hq : ∀ i ∈ S, 0 ≤ Q i)
    (norm : ∑ i ∈ S, Q i = 1)
    (hc : ∀ i ∈ S, 0 ≤ c i)
    (contrib : ∀ i ∈ S, a i ^ 2 = P i * c i * Q i)
    (loss : ∀ i ∈ S, c i ≤ v ^ (s i))
    (rangeS : ∀ i ∈ S, s i ∈ range (n+1))
    (mass : ∀ j ∈ range (n+1),
      ∑ i ∈ S with s i = j, P i = p^j * (1-p)^(n-j) * n.choose j) :
    (∑ i ∈ S, a i)^2 ≤ (1-p+p*v)^n := by
  calc
    _ ≤ (∑ i ∈ S, P i * c i) * ∑ i ∈ S, Q i :=
      sum_sq_le_sum_mul_sum_of_sq_eq_mul S
        (fun i hi => mul_nonneg (hp i hi) (hc i hi)) hq contrib
    _ ≤ ∑ i ∈ S, P i * v^(s i) := by
      rw [norm, mul_one]
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (loss i hi) (hp i hi)
    _ = _ := by
      rw [← sum_fiberwise_of_maps_to rangeS, add_comm (1-p), add_pow]
      apply sum_congr rfl
      intro j hj
      calc
        _ = ∑ i ∈ S with s i = j, P i * v^j := by
          apply sum_congr rfl
          intro i hi
          rw [(mem_filter.mp hi).2]
        _ = _ := by
          rw [← sum_mul, mass j hj, mul_pow]
          ring

#print axioms fullLaw
end StationaryWindows
