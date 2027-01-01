import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! Finite selection with explicit costs. The sampling law,
success probability and per-layer expectation are supplied by hand. -/
namespace SubsetBudget
open Finset

/-- Use b = floor(log₂(2(m+1)² - 1)) + 1. -/
theorem rounding (m : ℕ) :
    let b := (2*(m+1)^2 - 1).log2 + 1
    2*(m+1)^2 ≤ 2^b ∧ 2^b < 4*(m+1)^2 := by
  have hn : 2*(m+1)^2 - 1 ≠ 0 := by
    have h : 0 < (m+1)^2 := by positivity
    omega
  have hl := (Nat.le_log2 hn).mp le_rfl
  have hu := (Nat.log2_lt hn).mp (Nat.lt_succ_self _)
  dsimp
  constructor
  · omega
  · rw [pow_succ]
    omega

/-- A column succeeds with probability p per trial. Use r = 2^(q+1).
Scale the miss probability by four times the number of columns. -/
theorem missed (m r : ℕ) (p : ℝ) (hp : 0 ≤ p) (hu : p ≤ 1) (hr : 1 ≤ (r:ℝ)*p) :
    4 * 2^m * (1-p)^(r * (2*(m+1))) ≤ 1 := by
  have h1 : 2 ≤ (1+p)^r := by
    exact le_trans (by linarith : (2:ℝ) ≤ 1 + r*p) (one_add_mul_le_pow (by linarith) r)
  have hn : 0 ≤ 1-p := by linarith
  have h2 : 2 * (1-p)^r ≤ 1 := by
    refine le_trans (mul_le_mul_of_nonneg_right h1 (pow_nonneg hn r)) ?_
    rw [← mul_pow]
    exact pow_le_one₀ (by positivity) (by nlinarith [sq_nonneg p])
  have h3 : (4:ℝ) * 2^m ≤ 2^(2*(m+1)) := by
    rw [show (4:ℝ) = 2^2 by norm_num, ← pow_add]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  rw [pow_mul]
  refine le_trans (mul_le_mul_of_nonneg_right h3 (by positivity)) ?_
  rw [← mul_pow]
  exact pow_le_one₀ (by positivity) h2

/-- Choose one full tuple, without conditioning its cost on success. -/
theorem selection {Ω : Type*} [Fintype Ω] (m b : ℕ)
    (hb : (2:ℝ)^b ≤ 4 * (m+1:ℝ)^2)
    (p : Ω → ℝ) (hp : ∀ w, 0 ≤ p w) (hn : ∑ w, p w = 1)
    (cost : Ω → Fin (m+1) → ℝ) (hc : ∀ w q, 0 ≤ cost w q)
    (layer : ∀ q, ∑ w, p w * cost w q ≤ 4 * (m+1 : ℝ) * 2^b * (3/2)^m)
    (bad : Ω → Prop) [DecidablePred bad]
    (miss : ∑ w, p w * (if bad w then 1 else 0) ≤ 1/4) :
    ∃ w, ¬bad w ∧
      ∑ q, cost w q ≤ 64 * (m+1 : ℝ)^4 * (3/2)^m ∧
      2 * ∑ q, cost w q ≤ 128 * (m+1 : ℝ)^4 * (3/2)^m := by
  let t : ℝ := (m+1 : ℝ)^4 * (3/2)^m
  have ht : 0 < t := by unfold t; positivity
  have upper : (∑ w, p w * ∑ q, cost w q) ≤ 16 * t := by
    simp_rw [mul_sum]
    rw [sum_comm]
    refine le_trans (sum_le_sum fun q _ => layer q) ?_
    rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
    unfold t
    linarith [mul_le_mul_of_nonneg_left hb
      (show 0 ≤ ((m:ℝ)+1)^2 * (3/2)^m by positivity)]
  suffices ∃ w, ¬bad w ∧ ∑ q, cost w q ≤ 64*t by
    obtain ⟨w, good, h⟩ := this
    unfold t at h
    exact ⟨w, good, by linarith, by linarith⟩
  by_contra! reject
  have lo (w : Ω) : 64*t ≤ (∑ q, cost w q) + (if bad w then 1 else 0) * (64*t) := by
    by_cases h : bad w
    · rw [if_pos h, one_mul]
      exact le_add_of_nonneg_left (sum_nonneg fun q _ => hc w q)
    · rw [if_neg h, zero_mul, add_zero]
      exact (reject w h).le
  have lower := sum_le_sum (s := univ) (fun w _ => mul_le_mul_of_nonneg_left (lo w) (hp w))
  simp_rw [mul_add, ← mul_assoc (p _) (if _ then (1:ℝ) else 0)] at lower
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, hn] at lower
  linarith [mul_le_mul_of_nonneg_right miss (show 0 ≤ 64*t by positivity)]

#print axioms rounding
#print axioms missed
#print axioms selection
end SubsetBudget
