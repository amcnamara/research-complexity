import Random

/-!
Turn the finite report bound into a linear width requirement.
All logs are natural, so a base-two logarithm is written as a quotient.
-/

namespace Adaptive
open Real FullRead Finset

theorem initial (w : ℕ) : leaves 0 (w+1) = 1 := by
  unfold leaves
  rw [sum_range_succ']
  simp

theorem total_le (d w : ℕ) : leaves d w ≤ 2^d := by
  induction d generalizing w with
  | zero => cases w <;> simp [leaves, sum_range_succ']
  | succ d ih =>
    cases w with
    | zero => simp [leaves]
    | succ w =>
      rw [pascal, pow_succ]
      have l := ih (w+1)
      have r := ih w
      omega

theorem weighted (d w : ℕ) : (leaves d (w+1) : ℝ) ≤ 8^w * (9/8)^d := by
  induction d generalizing w with
  | zero =>
    rw [initial,Nat.cast_one,pow_zero,mul_one]
    exact one_le_pow₀ (by norm_num)
  | succ d ih =>
    rw [pascal,Nat.cast_add]
    cases w with
    | zero =>
      have h := ih 0
      rw [show leaves d 0 = 0 by simp [leaves],Nat.cast_zero,add_zero,pow_zero,one_mul]
      rw [pow_zero,one_mul] at h
      exact h.trans (pow_le_pow_right₀ (by norm_num) (Nat.le_succ _))
    | succ w =>
      refine (add_le_add (ih (w+1)) (ih w)).trans ?_
      rw [pow_succ (8:ℝ) w,pow_succ (9/8:ℝ) d]
      exact le_of_eq (by ring)

private theorem twice {n : ℕ} (hn : 0 < n) : 2*n ≤ 2^n := by
  change 1 ≤ n at hn
  induction n,hn using Nat.le_induction with
  | base => decide
  | succ n _ ih => rw [pow_succ]; omega

private theorem names {n : ℕ} (hn : 0 < n) (w : ℕ) :
    slots (2*n) w + 2 ≤ 2^(4*n) := by
  have h : slots (2*n) w ≤ 2^(3*n) := by
    rw [show 3*n = n+2*n by omega, pow_add]
    exact Nat.mul_le_mul (twice hn) (total_le _ _)
  have ge : 2^1 ≤ 2^(3*n) := Nat.pow_le_pow_right (by decide) (by omega)
  have step : 2^(3*n+1) ≤ 2^(4*n) := Nat.pow_le_pow_right (by decide) (by omega)
  rw [pow_succ] at step
  omega

private theorem log_bound {x d : ℕ} (hx : 0 < x) (e : x ≤ 2^d) : log x ≤ (d:ℝ) := by
  have a := log_le_log (Nat.cast_pos.mpr hx) (Nat.cast_le (α := ℝ) |>.mpr e)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at a
  have b : log 2 ≤ 1 := by
    have h := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
    linarith
  exact a.trans (by simpa using mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) d))

private theorem report_cost {n k : ℕ} (hn : 0 < n) (hk : 1 ≤ k)
    (small : k+2 ≤ 2^(4*n)) :
    log (Fintype.card (Report n k)) ≤ 13 * (n:ℝ) * k := by
  have a := log_bound hn (Nat.lt_two_pow_self.le)
  have b := log_bound (by omega) small
  push_cast at b
  rw [alphabet]
  push_cast
  rw [log_mul (by positivity) (by positivity),log_pow,
    log_mul (by positivity) (by positivity),log_pow]
  have pos : (n:ℝ) ≤ (n:ℝ)*k := by
    simpa using mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ k by exact_mod_cast hk)
      (Nat.cast_nonneg (α := ℝ) n)
  have c := mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α := ℝ) k)
  have e := mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) k)
  norm_num
  linarith only [b,c,e,pos]

theorem finite_width {n w : ℕ} (hn : 0 < n)
    (h : (2:ℝ)^n ≤ 18 * log (alphabetSize n (w+1))) :
    (2:ℝ)^n ≤ 468 * (n:ℝ)^2 * leaves (2*n) (w+1) := by
  have hk : 1 ≤ slots (2*n) (w+1) := Nat.mul_pos (by omega) (leaves_pos _ _)
  have b := report_cost hn hk (names hn (w+1))
  apply h.trans
  apply (mul_le_mul_of_nonneg_left b (by norm_num : (0:ℝ) ≤ 18)).trans
  unfold slots
  push_cast
  exact le_of_eq (by ring)

private theorem small_log : 4 * log (9/8) ≤ log 2 := by
  have h := log_le_log (by norm_num : (0:ℝ) < (9/8)^4)
    (by norm_num : (9/8:ℝ)^4 ≤ 2)
  rw [log_pow] at h
  norm_num at h
  exact h

theorem linear {n w : ℕ} (hn : 0 < n) (hw : 0 < w)
    (h : (2:ℝ)^n ≤ 18 * log (alphabetSize n w)) :
    1 + (n:ℝ)/6 - log (468 * (n:ℝ)^2) / log 2 / 3 ≤ w := by
  cases w with
  | zero => omega
  | succ w =>
    have e := (finite_width hn h).trans
      (mul_le_mul_of_nonneg_left (weighted (2*n) w) (by positivity))
    have t := log_le_log (by positivity) e
    rw [log_pow,log_mul (by positivity) (by positivity),
      log_mul (x := (8:ℝ)^w) (by positivity) (by positivity),log_pow,log_pow] at t
    have l8 : log 8 = 3 * log 2 := by
      have q := log_pow 2 3
      norm_num at q
      exact q
    rw [l8] at t
    push_cast at t ⊢
    have l2 : 0 < log 2 := log_pos (by norm_num)
    have a := mul_le_mul_of_nonneg_left small_log (Nat.cast_nonneg (α := ℝ) n)
    apply (mul_le_mul_iff_of_pos_right l2).mp
    rw [sub_mul,div_mul_eq_mul_div,div_mul_cancel₀ _ l2.ne']
    linarith only [a,t]

variable {n : ℕ} {R S : Type} [Fintype R] [Fintype S] [Nonempty S]

theorem average_width (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (fresh : ∀ r, (M r).Fresh) (good : average M p) :
    1 + (n:ℝ)/6 - log (468 * (n:ℝ)^2) / log 2 / 3 ≤ Fintype.card S :=
  linear hn Fintype.card_pos (average_bound hn M p hp unit fresh good)

/-- The ticket's public-coin lower bound. There is no pointwise or
simultaneous accuracy hypothesis on any individual seed. -/
theorem pointwise_width (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (fresh : ∀ r, (M r).Fresh) (good : pointwise M p) :
    1 + (n:ℝ)/6 - log (468 * (n:ℝ)^2) / log 2 / 3 ≤ Fintype.card S :=
  average_width hn M p hp unit fresh (pointwise_average unit good)

#print axioms finite_width
#print axioms average_width
#print axioms pointwise_width
end Adaptive
