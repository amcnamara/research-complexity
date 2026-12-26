import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace PoolCounts
open Finset

/-- Each extra clear position yields at least one extra subset. -/
theorem many (n k : ℕ) : n ≤ n.choose (k+1) + k := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases h : k ≤ n
    · have hp := Nat.choose_pos h
      rw [Nat.choose_succ_succ]
      change n + 1 ≤ n.choose k + n.choose (k+1) + k
      omega
    · omega

/-- Count all surviving choices after one set of marks. Here ℓ = k+1. -/
theorem pointwise (k h clear misses fill : ℕ)
    (total : clear + misses = k+1+h) :
    h+1 ≤ (if fill = 0 then clear.choose (k+1) else 0)
        + misses + (h+1)*fill := by
  split
  · have := many clear k
    omega
  · have bound : (h+1)*1 ≤ (h+1)*fill := Nat.mul_le_mul_left _ (by omega)
    omega

/-- Marginals averaged over equiprobable outcomes, with denominators cleared. -/
theorem combined {A : Type} (W : Finset A)
    (survive miss fill : A → ℕ) (h d b u : ℕ)
    (each : ∀ i ∈ W, h+1 ≤ survive i + miss i + (h+1)*fill i)
    (first : d * ∑ i ∈ W, miss i ≤ b * W.card)
    (other : (h+1) * (d * ∑ i ∈ W, fill i) ≤ u * W.card) :
    d * (W.card * (h+1)) ≤ d * (∑ i ∈ W, survive i) + (b+u)*W.card := by
  have hs := Nat.mul_le_mul_left d (sum_le_sum (s := W) each)
  rw [sum_const, Nat.nsmul_eq_mul, sum_add_distrib, sum_add_distrib,
      ← mul_sum, Nat.mul_add d _ ((h+1) * ∑ i ∈ W, fill i),
      Nat.mul_add d _ (∑ i ∈ W, miss i), Nat.mul_left_comm d (h+1)] at hs
  rw [Nat.add_mul]
  omega

#print axioms many
#print axioms pointwise
#print axioms combined
end PoolCounts
