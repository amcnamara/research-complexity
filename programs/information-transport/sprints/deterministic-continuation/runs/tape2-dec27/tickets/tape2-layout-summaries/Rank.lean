import Mathlib.Data.Nat.Log
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Packet
open Finset

/-- A successful response of rank r leaves at most one r-th of the
    candidates. Use only the successful prefix, even on omitted words. -/
theorem rankProduct (s r : ℕ → ℕ) (n : ℕ)
    (pos : ∀ j < n, 0 < r j)
    (step : ∀ j < n, r j * s (j+1) ≤ s j) :
    2 ^ (∑ j ∈ range n, Nat.log 2 (r j)) * s n ≤ s 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_add, Nat.mul_assoc]
    have le := Nat.mul_le_mul_right (s (n+1))
      (Nat.pow_log_le_self 2 (Nat.ne_of_gt (pos n (Nat.lt_succ_self n))))
    exact (Nat.mul_le_mul_left _ (le.trans (step n (Nat.lt_succ_self n)))).trans
      (ih (fun j hj => pos j (Nat.lt_succ_of_lt hj))
          (fun j hj => step j (Nat.lt_succ_of_lt hj)))

theorem rankBits (s r : ℕ → ℕ) (n h t : ℕ) (start : s 0 ≤ 2 ^ h)
    (remain : 0 < s n) (pos : ∀ j < n, 0 < r j)
    (step : ∀ j < n, r j * s (j+1) ≤ s j)
    (sentinel : ℕ) (space : 2*n + sentinel ≤ 2*t) :
    (∑ j ∈ range n, 2 * (Nat.log 2 (r j) + 1)) + sentinel ≤ 2*h + 2*t := by
  have hp := (rankProduct s r n pos step).trans start
  have le : (∑ j ∈ range n, Nat.log 2 (r j)) ≤ h := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    exact (Nat.le_mul_of_pos_right _ remain).trans hp
  rw [← Finset.mul_sum, Finset.sum_add_distrib]
  have units : (∑ _j ∈ range n, (1 : ℕ)) = n := by simp
  rw [units]
  omega

#print axioms rankProduct
#print axioms rankBits
end Packet
