import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.ByContra

open Finset
namespace ThresholdFloor

-- A public menu can have a different maximizing setting at each row.
theorem select {ι κ : Type*} (rows : Finset ι) (menu : Finset κ)
    (a : ι → κ → ℝ) (choice : ι → κ) (bound : ℝ)
    (h : ∀ i ∈ rows, choice i ∈ menu)
    (ha : ∀ i ∈ rows, ∀ w ∈ menu, 0 ≤ a i w)
    (hm : ∀ w ∈ menu, ∑ i ∈ rows, a i w ≤ bound) :
    ∑ i ∈ rows, a i (choice i) ≤ menu.card * bound := by
  calc
    _ ≤ ∑ i ∈ rows, ∑ w ∈ menu, a i w :=
      sum_le_sum (fun i hi => single_le_sum (ha i hi) (h i hi))
    _ = ∑ w ∈ menu, ∑ i ∈ rows, a i w := sum_comm
    _ ≤ ∑ _w ∈ menu, bound := sum_le_sum hm
    _ = _ := by rw [sum_const, nsmul_eq_mul]

-- Take the s-th root after the moment sum, with s=h+1.
theorem menu_root (h : ℕ) (x b : ℝ) (hb : 0 ≤ b)
    (moment : x^(h+1) ≤ 2^h * b^(h+1)) :
    x ≤ 2 * b := by
  by_contra! hc
  have high : (2*b)^(h+1) < x^(h+1) :=
    pow_lt_pow_left₀ hc (by linarith) (Nat.succ_ne_zero _)
  rw [mul_pow, pow_succ (2 : ℝ)] at high
  nlinarith [mul_nonneg (show (0:ℝ) ≤ 2^h by positivity)
    (pow_nonneg hb (h+1))]

-- A density at least one half controls the chi-square denominator.
theorem chi (p q : ℝ) (hq : 1/2 ≤ q) :
    (p-q)^2/q ≤ 2*(p-q)^2 := by
  apply (div_le_iff₀ (by linarith : 0 < q)).mpr
  nlinarith [mul_le_mul_of_nonneg_right hq (sq_nonneg (p-q))]

theorem decision (n s d a tv risk : ℝ)
    (positive : 0 < a) (kl : d * a^2 ≤ 192*n*s^2)
    (small : 384*n*s^2 ≤ a^2)
    (pinsker : 2*tv^2 ≤ d)
    (testing : 1-tv ≤ 32*risk) : 1/64 ≤ risk := by
  have hd : d ≤ 1/2 := by
    apply le_of_mul_le_mul_right _ (pow_pos positive 2)
    linarith
  nlinarith [sq_nonneg (tv - 1/2)]

#print axioms select
#print axioms menu_root
#print axioms chi
#print axioms decision
end ThresholdFloor
