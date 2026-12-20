import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SignInformation
open Finset

/-- Compare the low-bit test against its value after flipping that bit.
The inequality permits a nonnegative additive error on bad words. -/
theorem flip {X : Type} [Fintype X] (e : Equiv.Perm X)
    (mass test low error : X → ℝ) (s : ℝ)
    (one : ∀ x, mass x * low x * test x ≤
      s^2 * (mass (e x) * test (e x)) + error x) :
    (∑ x, mass x * low x * test x) ≤
      s^2 * (∑ x, mass x * test x) + ∑ x, error x := by
  have h := sum_le_sum (s:=univ) fun x _ => one x
  rw [sum_add_distrib, ← mul_sum, Equiv.sum_comp e (fun x => mass x * test x)] at h
  exact h

/-- If the dependent test is much smaller than its independent
counterpart, a squared discrepancy lower bound follows. -/
theorem gap (s M m low dev err : ℝ)
    (hs : 0 ≤ s) (h1 : s ≤ 1) (hm : m ≤ M)
    (hu : low ≤ s^2*M + err)
    (hl : s*M ≤ low + dev)
    (he : 2*err ≤ (s-s^2)*m)
    (hpos : 0 ≤ m) :
    ((s-s^2)*m)^2 ≤ 4*dev^2 := by
  have a : 0 ≤ s-s^2 := by nlinarith
  have b : (s-s^2)*m ≤ 2*dev := by
    linarith [mul_le_mul_of_nonneg_left hm a]
  nlinarith [mul_self_le_mul_self (mul_nonneg a hpos) b]

#print axioms flip
#print axioms gap
end SignInformation

namespace SignInformation
/-- A sequence of uniformly bounded oriented square contrasts cannot drop
by a fixed positive amount along a sufficiently long chain of count shifts. -/
theorem telescope (N : ℕ) (D : ℕ → ℝ) (B gap : ℝ)
    (first : D 0 ≤ 4*B) (last : -4*B ≤ D N)
    (steps : ∀ k < N, gap ≤ D k - D (k+1)) :
    (N : ℝ)*gap ≤ 8*B := by
  have h : ∀ n ≤ N, (n : ℝ)*gap ≤ D 0 - D n := by
    intro n
    induction n with
    | zero => intro _; simp
    | succ n ih =>
      intro le
      rw [Nat.cast_succ, add_mul, one_mul]
      linarith [ih (Nat.le_of_succ_le le), steps n le]
  linarith [h N le_rfl]

#print axioms telescope
end SignInformation
