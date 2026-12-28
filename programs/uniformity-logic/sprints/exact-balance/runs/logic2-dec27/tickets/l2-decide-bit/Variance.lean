import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace ClockBit
open Finset

-- z s j = U times the success indicator at index j of seed s, minus A.
-- Pairwise moments suffice. There is no joint independence assumption.
theorem variance (seeds : Finset ℕ) (z : ℕ → ℕ → ℤ) (M : ℕ) (V : ℤ)
    (mom : ∀ i < M, ∀ j < M, (∑ s ∈ seeds, z s i * z s j) =
      if i = j then V else 0) :
    (∑ s ∈ seeds, (∑ i ∈ range M, z s i)^2) = (M : ℤ)*V := by
  simp only [sq, sum_mul, mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ _i ∈ range M, V := by
      apply sum_congr rfl
      intro i hi
      rw [sum_comm]
      calc
        _ = ∑ j ∈ range M, if i = j then V else 0 := by
          apply sum_congr rfl
          intro j hj
          simpa only [mul_comm] using mom i (mem_range.mp hi) j (mem_range.mp hj)
        _ = V := by rw [sum_ite_eq, if_pos hi]
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]

theorem eighth (seeds bad : Finset ℕ) (d : ℕ → ℤ) {q U A : ℤ}
    (hq : 0 < q) (hu : 0 < U)
    (within : bad ⊆ seeds)
    (varianceEq : (∑ s ∈ seeds, (d s)^2) = seeds.card*(2*q^2)*A*(U-A))
    (far : ∀ s ∈ bad, (2*q*U)^2 ≤ (d s)^2) :
    8*(bad.card : ℤ) ≤ (seeds.card : ℤ) := by
  have low : (bad.card : ℤ)*(2*q*U)^2 ≤ seeds.card*(2*q^2)*A*(U-A) := by
    calc
      _ = ∑ _s ∈ bad, (2*q*U)^2 := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ s ∈ bad, (d s)^2 := sum_le_sum far
      _ ≤ ∑ s ∈ seeds, (d s)^2 :=
        sum_le_sum_of_subset_of_nonneg within (fun s _ _ => sq_nonneg (d s))
      _ = _ := varianceEq
  have slack : 0 ≤ (seeds.card : ℤ)*(2*q^2)*(U-2*A)^2 := by positivity
  refine Int.le_of_mul_le_mul_left ?_ (by positivity : 0 < 2*q^2*U^2)
  linarith only [low, slack]

#print axioms variance
#print axioms eighth
end ClockBit
