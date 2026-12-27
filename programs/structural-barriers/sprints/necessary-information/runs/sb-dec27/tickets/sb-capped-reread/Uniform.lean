import Lower
import Cap
import Mathlib.Data.Complex.ExponentialBounds

/-!
An explicit constant factor at the assigned cap. No limiting argument.
-/

namespace CappedReread
open Real FullRead Reread

theorem absorb {n w : ℕ} (hn : 1024 ≤ n)
    (h : 2^n ≤ 126*n^3*(cap n+1)*(w+(cap n+1)).choose (cap n+1)) :
    n^(cap n+1) ≤ 2^(cap n+1)*(w+(cap n+1)).choose (cap n+1) := by
  have kp := cap_pos (n := n) (by omega)
  let c := (w+(cap n+1)).choose (cap n+1)
  calc
    n^(cap n+1) = n^2 * n^(cap n-1) := by
      rw [← Nat.pow_add,show 2+(cap n-1) = cap n+1 by omega]
    _ ≤ n^2 * 2^n := Nat.mul_le_mul_left _ (previous (n := n) (by omega)).le
    _ ≤ n^2 * (126*n^3*(cap n+1)*c) := Nat.mul_le_mul_left _ h
    _ = 126*n^5*(cap n+1)*c := by ring
    _ ≤ _ := Nat.mul_le_mul_right _ (polynomial hn)

theorem explicit {n w b : ℕ} (hn : 42 ≤ n) (hb : 0 < b)
    (h : n^b ≤ 2^b * (w+b).choose b) : n*b ≤ 7*w := by
  let t := w+b
  have tp : (0:ℝ) < t := Nat.cast_pos.mpr (by unfold t; omega)
  have bp : (0:ℝ) < b := Nat.cast_pos.mpr hb
  have e : exp 1 ≤ 3 := exp_one_lt_d9.le.trans (by norm_num)
  have pw : (n:ℝ)^b ≤ 2^b * (t.choose b : ℝ) := by exact_mod_cast h
  have le : ((b:ℝ)/t*n)^b ≤ 6^b := by
    calc
      _ = ((b:ℝ)/t)^b * (n:ℝ)^b := by rw [mul_pow]
      _ ≤ ((b:ℝ)/t)^b * (2^b * (t.choose b : ℝ)) := mul_le_mul_of_nonneg_left pw (by positivity)
      _ = 2^b * (((b:ℝ)/t)^b * t.choose b) := by ring
      _ ≤ 2^b * exp b := mul_le_mul_of_nonneg_left (term hb (Nat.le_add_left b w)) (by positivity)
      _ = (2*exp 1)^b := by rw [mul_pow,← exp_nat_mul,mul_one]
      _ ≤ _ := pow_le_pow_left₀ (by positivity) (by linarith only [e]) _
  have small : (b:ℝ)/t*n ≤ 6 := le_of_not_gt (fun bad =>
    (not_lt_of_ge le) (pow_lt_pow_left₀ bad (by norm_num) hb.ne'))
  have bound : (n:ℝ)*b ≤ 6*t := by
    rw [div_mul_eq_mul_div,mul_comm (b:ℝ)] at small
    exact (div_le_iff₀ tp).mp small
  have numeric : n*b ≤ 6*(w+b) := by exact_mod_cast bound
  have extra := Nat.mul_le_mul_right b hn
  omega

variable {n : ℕ} {S R : Type} [Fintype S] [Fintype R]

theorem constant (hn : 1024 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (limit : ∀ r, (M r).limited (cap n))
    (good : average M p) :
    n*(cap n+1) ≤ 7*Fintype.card S :=
  explicit (by omega) (Nat.succ_pos _) (absorb hn
    (finite (by omega) (average_bound (by omega) M p hp unit quota limit good)))

theorem pointwise (hn : 1024 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (limit : ∀ r, (M r).limited (cap n))
    (good : Reread.pointwise M p) :
    n*(cap n+1) ≤ 7*Fintype.card S :=
  constant hn M p hp unit quota limit (pointwise_average unit good)

#print axioms constant
#print axioms pointwise
end CappedReread
