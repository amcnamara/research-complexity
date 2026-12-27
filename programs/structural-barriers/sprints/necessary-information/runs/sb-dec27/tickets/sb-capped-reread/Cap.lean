import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Use the smallest k with n^k at least 2^n. Estimate the cost of rounding
and the polynomial in the finite lower bound together.
-/

namespace CappedReread

def cap (n : ℕ) := Nat.clog n (2^n)

theorem cap_pos {n : ℕ} (hn : 2 ≤ n) : 0 < cap n :=
  Nat.clog_pos hn (by have : n < 2^n := Nat.lt_two_pow_self; omega)

theorem cap_le {n : ℕ} (hn : 2 ≤ n) : cap n ≤ n :=
  (Nat.le_pow_iff_clog_le hn).mp (Nat.pow_le_pow_left hn _)

theorem covers {n : ℕ} (hn : 2 ≤ n) : 2^n ≤ n^cap n :=
  Nat.le_pow_clog hn _

theorem previous {n : ℕ} (hn : 2 ≤ n) : n^(cap n-1) < 2^n :=
  Nat.pow_pred_clog_lt_self hn (by have : n < 2^n := Nat.lt_two_pow_self; omega)

theorem square {d : ℕ} (h : 10 ≤ d) : 7*(d+1)^2 ≤ 2^d := by
  induction d,h using Nat.le_induction with
  | base => decide
  | succ d hd ih =>
    rw [Nat.pow_succ 2 d]
    nlinarith [Nat.mul_le_mul_left d hd]

theorem polynomial {n : ℕ} (hn : 1024 ≤ n) : 126*n^5*(cap n+1) ≤ 2^(cap n+1) := by
  let d := Nat.log 2 n
  have ge : 10 ≤ d := Nat.le_log_of_pow_le (by decide) hn
  have small : 2^d ≤ n := Nat.pow_log_le_self 2 (by omega)
  have large : n ≤ 2^(d+1) := (Nat.lt_pow_succ_log_self (by decide) n).le
  have size : 2^n ≤ 2^((d+1)*cap n) := by
    rw [Nat.pow_mul]
    exact (covers (n := n) (by omega)).trans (Nat.pow_le_pow_left large _)
  have upper : n ≤ (d+1)*cap n := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp size
  have thin : (7*(d+1)) * (d+1) ≤ cap n * (d+1) := by
    rw [Nat.mul_assoc,← Nat.pow_two,Nat.mul_comm (cap n)]
    exact (square ge).trans (small.trans upper)
  have le : 7*(d+1) ≤ cap n := Nat.le_of_mul_le_mul_right thin (by omega)
  have cost : 126*(cap n+1) ≤ n^2 := by
    have := cap_le (n := n) (by omega)
    nlinarith [Nat.mul_le_mul_right n hn]
  calc
    _ = n^5*(126*(cap n+1)) := by ring
    _ ≤ n^5*n^2 := Nat.mul_le_mul_left _ cost
    _ = n^7 := (Nat.pow_add n 5 2).symm
    _ ≤ (2^(d+1))^7 := Nat.pow_le_pow_left large _
    _ ≤ 2^(cap n+1) := by
      rw [← Nat.pow_mul]
      exact Nat.pow_le_pow_right (by decide) (by omega)

#print axioms polynomial
end CappedReread
