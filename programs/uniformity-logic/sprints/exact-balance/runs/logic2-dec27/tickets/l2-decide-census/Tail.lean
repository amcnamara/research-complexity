import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Ring.Nat

/-! Integer estimates for the reverse comparison.  The largest length left
    after charging the bounded histories has the least remaining deadline.
    Errors at lower lengths may be as large as their full word counts. -/

namespace Deadline
open Finset

theorem firstBudget {k L a : ℕ} (bin : 2*(k+1) ≤ L)
    (still : L < (k+1)*2^a)
    (next : 2 ≤ a → (k+1)*2^(a-2) ≤ L) :
    2 ≤ a ∧ (k+1)*2^a ≤ 4*L := by
  have large : 2 ≤ a := by
    by_contra small
    have h : 2^a ≤ (2:ℕ)^1 := Nat.pow_le_pow_right (by decide) (by omega)
    have p := Nat.mul_le_mul_left (k+1) h
    rw [pow_one] at p
    omega
  refine ⟨large, ?_⟩
  calc
    (k+1)*2^a = (k+1)*(2^(a-2)*2^2) := by
      rw [← pow_add, Nat.sub_add_cancel large]
    _ = ((k+1)*2^(a-2))*4 := by rw [← Nat.mul_assoc]; rfl
    _ ≤ L*4 := Nat.mul_le_mul_right 4 (next large)
    _ = 4*L := Nat.mul_comm _ _

-- c is the first index of the accurate end of the bin. For j < c only
-- the trivial clipped bound is used. V is an arbitrary precision factor.
theorem geometric (f : ℕ → ℕ) (V c n : ℕ)
    (bounded : ∀ j < n, f j ≤ 2^j)
    (accurate : ∀ j < n, c ≤ j → V*f j ≤ 2^j) :
    V * (∑ j ∈ range n, f j) ≤ 2^n + V*2^(min c n) := by
  induction n with
  | zero =>
    rw [sum_range_zero, Nat.mul_zero]
    exact Nat.zero_le _
  | succ n ih =>
    have prior := ih (fun j hj => bounded j (by omega))
      (fun j hj => accurate j (by omega))
    rw [sum_range_succ, Nat.mul_add, pow_succ]
    by_cases h : c ≤ n
    · rw [min_eq_left h] at prior
      rw [min_eq_left (by omega : c ≤ n+1)]
      have last := accurate n (by omega) h
      omega
    · rw [min_eq_right (by omega : n ≤ c)] at prior
      rw [min_eq_right (by omega : n+1 ≤ c), pow_succ, ← Nat.mul_assoc]
      have last := Nat.mul_le_mul_left V (bounded n (by omega))
      omega

theorem offsets (f : ℕ → ℕ) {V I m : ℕ} (fit : I ≤ m+1)
    (bounded : ∀ j < m+1, f j ≤ 2^j)
    (accurate : ∀ j < m+1, m+1-I ≤ j → V*f j ≤ 2^j) :
    (V * (∑ j ∈ range (m+1), f j)) * 2^I ≤ (2^I+V)*2^(m+1) := by
  have h := geometric f V (m+1-I) (m+1) bounded accurate
  rw [min_eq_left (Nat.sub_le _ _)] at h
  apply (Nat.mul_le_mul_right (2^I) h).trans
  rw [Nat.add_mul, Nat.mul_assoc V, ← pow_add (2:ℕ) (m+1-I) I, Nat.sub_add_cancel fit,
    Nat.add_mul, Nat.mul_comm (2^(m+1)) (2^I)]

#print axioms firstBudget
#print axioms geometric
#print axioms offsets
end Deadline
