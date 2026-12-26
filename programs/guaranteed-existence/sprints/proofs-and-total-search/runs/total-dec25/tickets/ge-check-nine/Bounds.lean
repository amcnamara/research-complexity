import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! The quantitative passage from two port discrepancies to the real mass
threshold. B is positive with B² = 2^(n*n), so no exponent is rounded. -/

namespace ResidualCheck
open Finset

theorem slots {n : ℕ} (hn : 5 ≤ n) : 4*n+1 ≤ 2^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ]
    omega

theorem exponent {n q : ℕ} (hn : 128 ≤ n) (hq : q ≤ n / 32) :
    2 * (1 + n*q + (n+2)*(2*q+1)) ≤ n*n := by
  have h : 32*q ≤ n := by omega
  nlinarith [Nat.mul_le_mul_left n h, Nat.mul_le_mul_left n hn]

theorem budget {n q : ℕ} (hn : 128 ≤ n) (hq : q ≤ n / 32)
    {B : ℝ} (hp : 0 < B) (hB : B^2 = 2^(n*n)) :
    2 * (4*(n:ℝ)+1)^q * (2^((n+2)*(2*q+1)) / 2^(n*n)) ≤ 1 / B := by
  have h : 4*(n:ℝ)+1 ≤ 2^n := by
    exact_mod_cast (slots (n := n) (by omega))
  let k := 1 + n*q + (n+2)*(2*q+1)
  have hb : (2 : ℝ)^k ≤ B := by
    have hh : ((2 : ℝ)^k)^2 ≤ B^2 := by
      rw [← pow_mul, hB, mul_comm k]
      exact pow_le_pow_right₀ (by norm_num) (exponent hn hq)
    nlinarith
  have upper : 2 * (4*(n:ℝ)+1)^q * 2^((n+2)*(2*q+1)) ≤ B := by
    refine le_trans ?_ hb
    calc
      _ ≤ 2 * ((2:ℝ)^n)^q * 2^((n+2)*(2*q+1)) := by gcongr
      _ = (2:ℝ)^k := by
        unfold k
        rw [pow_add, pow_add, pow_one, pow_mul (2:ℝ) n q]
  rw [← mul_div_assoc, ← hB, div_le_div_iff₀ (by positivity) hp]
  simpa [sq] using mul_le_mul_of_nonneg_right upper hp.le

/-- No cancellation between expanded monomials, or between two unmatched
ports of opposite orientations, is required for the upper estimate. -/
theorem aggregate {I : Type*} [Fintype I] (w left right : I → ℝ)
    {n q : ℕ} (hn : 128 ≤ n) (hq : q ≤ n / 32)
    {B : ℝ} (hp : 0 < B) (hB : B^2 = 2^(n*n))
    (hw : ∑ i, |w i| ≤ (4*(n:ℝ)+1)^q)
    (hl : ∀ i, |left i| ≤ (2 : ℝ)^((n+2)*(2*q+1)) / 2^(n*n))
    (hr : ∀ i, |right i| ≤ (2 : ℝ)^((n+2)*(2*q+1)) / 2^(n*n)) :
    |∑ i, w i * (left i - right i)| ≤ 1 / B := by
  let C := (2 : ℝ)^((n+2)*(2*q+1)) / 2^(n*n)
  calc
    _ ≤ ∑ i, |w i * (left i - right i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |w i| * (C+C) := by
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left
        ((abs_sub _ _).trans (add_le_add (hl i) (hr i))) (abs_nonneg _)
    _ ≤ (4*(n:ℝ)+1)^q * (C+C) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right hw (by unfold C; positivity)
    _ = 2 * (4*(n:ℝ)+1)^q * C := by ring
    _ ≤ _ := budget hn hq hp hB

theorem unary {n q : ℕ} (hq : q ≤ n / 32)
    {B : ℝ} (hp : 0 < B) (hB : B^2 = 2^(n*n)) :
    (4/3:ℝ)^q ≤ B := by
  have h : 2*q ≤ n*n := by nlinarith [show 32*q ≤ n by omega]
  have hsq : ((2:ℝ)^q)^2 ≤ B^2 := by
    rw [← pow_mul, hB, mul_comm q]
    exact pow_le_pow_right₀ (by norm_num) h
  calc
    _ ≤ (2:ℝ)^q := by gcongr; norm_num
    _ ≤ B := by nlinarith

#print axioms slots
#print axioms exponent
#print axioms budget
#print axioms aggregate
#print axioms unary

end ResidualCheck
