import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PortExposure

open Finset

/-- Each unmatched port may retain its parent term and make at most
4n extensions. Branch weights here are relative upper bounds. -/
inductive Charge (n : ℕ) : ℕ → ℝ → Prop
  | base (c : ℝ) (h : c ≤ 1) : Charge n 0 c
  | step {j : ℕ} {c a : ℝ} {m : ℕ} (f : Fin m → ℝ)
      (size : m ≤ 4*n)
      (keep : Charge n j a)
      (extend : ∀ i, Charge n j (f i))
      (cost : c ≤ a + 2 / (n : ℝ) * ∑ i, f i) :
      Charge n (j+1) c

theorem treeBound {n q : ℕ} (hn : 0 < (n : ℝ)) {c : ℝ}
    (tree : Charge n q c) : c ≤ (9:ℝ)^q := by
  induction tree with
  | base c h => simpa using h
  | @step j c a m f size _ _ cost ha hf =>
    have hsize : (m:ℝ) ≤ 4 * n := by exact_mod_cast size
    have hs : (∑ i, f i) ≤ 4 * (n:ℝ) * 9^j := by
      calc
        _ ≤ ∑ _i : Fin m, (9:ℝ)^j := sum_le_sum fun i _ => hf i
        _ = (m:ℝ) * 9^j := by simp
        _ ≤ _ := mul_le_mul_of_nonneg_right hsize (by positivity)
    calc
      _ ≤ _ := cost
      _ ≤ 9^j + 2 / (n:ℝ) * (4 * n * 9^j) :=
        add_le_add ha (mul_le_mul_of_nonneg_left hs (by positivity))
      _ = (9:ℝ)^(j+1) := by rw [pow_succ]; field_simp; ring

/-- Opposite ports are counted by their slots, even when their activity
is shared. H is the left normalization and K the opposite count. -/
theorem defect {H K s x y : ℝ} (hs : s < H)
    (edgeSum : (H-s)*y = (K-s)*x) : x-y = (H-K)*x/(H-s) := by
  apply (eq_div_iff (sub_ne_zero.mpr (ne_of_gt hs))).2
  nlinarith

/-- Keep the constant in the denominator of the small terminal error. -/
theorem terminal {n q : ℕ} {mass : ℝ} (hq : 8*q ≤ n)
    (h : mass * 2^n ≤ (9:ℝ)^q) :
    mass * 2^(n/2) ≤ 1 := by
  have power : (9:ℝ)^q * 2^(n/2) ≤ (2:ℝ)^n := by
    calc
      _ ≤ ((2:ℝ)^4)^q * 2^(n/2) := by
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
      _ = (2:ℝ)^(4*q+n/2) := by rw [pow_add, pow_mul]
      _ ≤ _ := pow_le_pow_right₀ (by norm_num) (by omega)
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < 2^n by positivity)
  rw [one_mul, mul_right_comm]
  exact le_trans (mul_le_mul_of_nonneg_right h (by positivity)) power

#print axioms treeBound
#print axioms defect
#print axioms terminal
end PortExposure
