import Mixture

/-!
Growth from the report alphabet. The score and coarse log estimates
follow sb-random-width. Weighting the Pascal recurrence at q depending
on n recovers the leading constant for a quadratic probe budget.
-/

namespace Reread
open Real FullRead Adaptive Finset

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


private theorem names {d : ℕ} (hd : 0 < d) (w : ℕ) :
    slots d w + 2 ≤ 2^(3*d) := by
  have h : slots d w ≤ 2^(2*d) := by
    rw [show 2*d = d+d by omega, pow_add]
    exact Nat.mul_le_mul Nat.lt_two_pow_self.le (total_le _ _)
  have ge : 2^1 ≤ 2^(2*d) := Nat.pow_le_pow_right (by decide) (by omega)
  have step : 2^(2*d+1) ≤ 2^(3*d) := Nat.pow_le_pow_right (by decide) (by omega)
  rw [pow_succ] at step
  omega

private theorem log_bound {x d : ℕ} (hx : 0 < x) (e : x ≤ 2^d) : log x ≤ (d:ℝ) := by
  have a := log_le_log (Nat.cast_pos.mpr hx) (Nat.cast_le (α := ℝ) |>.mpr e)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at a
  have b : log 2 ≤ 1 := by
    have h := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
    linarith
  exact a.trans (by simpa using mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) d))


private theorem report_cost {n k d : ℕ} (hn : 0 < n) (nd : n ≤ d) (hk : 1 ≤ k)
    (small : k+2 ≤ 2^(3*d)) :
    log (Fintype.card (Report n k)) ≤ 10 * (d:ℝ) * k := by
  have a := log_bound hn (Nat.lt_two_pow_self.le.trans (Nat.pow_le_pow_right (by decide) nd))
  have b := log_bound (by omega) small
  push_cast at b
  rw [alphabet]
  push_cast
  rw [log_mul (by positivity) (by positivity),log_pow,
    log_mul (by positivity) (by positivity),log_pow]
  have pos : (d:ℝ) ≤ (d:ℝ)*k := by
    simpa using mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ k by exact_mod_cast hk)
      (Nat.cast_nonneg (α := ℝ) d)
  have c := mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α := ℝ) k)
  have e := mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) k)
  norm_num
  linarith only [b,c,e,pos]

theorem finite_bound {n w : ℕ} (hn : 0 < n)
    (h : (2:ℝ)^n ≤ 18 * log (alphabetSize n (w+1))) :
    (2:ℝ)^n ≤ 180 * (n:ℝ)^4 * leaves (n^2) (w+1) := by
  have nd : n ≤ n^2 := Nat.le_self_pow (by decide) _
  have hk : 1 ≤ slots (n^2) (w+1) := Nat.mul_pos (by omega) (leaves_pos _ _)
  have b := report_cost hn nd hk (names (by omega) (w+1))
  apply h.trans
  apply (mul_le_mul_of_nonneg_left b (by norm_num : (0:ℝ) ≤ 18)).trans
  unfold slots
  push_cast
  exact le_of_eq (by ring)

/-- Weighted binomial sum, with q chosen after the depth is known. -/
theorem tilted (d w : ℕ) {q : ℝ} (hq : 1 < q) :
    (leaves d (w+1) : ℝ) ≤ q^w * (1+1/q)^d := by
  have pos : 0 < q := by linarith
  induction d generalizing w with
  | zero =>
    rw [initial,Nat.cast_one,pow_zero,mul_one]
    exact one_le_pow₀ hq.le
  | succ d ih =>
    rw [pascal,Nat.cast_add]
    cases w with
    | zero =>
      have h := ih 0
      rw [show leaves d 0 = 0 by simp [leaves],Nat.cast_zero,add_zero,pow_zero,one_mul]
      rw [pow_zero,one_mul] at h
      have big : 1 ≤ 1+1/q := le_add_of_nonneg_right (by positivity)
      exact h.trans (pow_le_pow_right₀ big (Nat.le_succ _))
    | succ w =>
      refine (add_le_add (ih (w+1)) (ih w)).trans ?_
      rw [pow_succ q w,pow_succ (1+1/q) d]
      exact le_of_eq (by field_simp; ring)

theorem from_weight {n w : ℕ} (hn : 0 < n) {q : ℝ} (hq : 1 < q)
    (h : (2:ℝ)^n ≤ 18 * log (alphabetSize n (w+1))) :
    (n:ℝ) * log 2 ≤ log (180 * (n:ℝ)^4) + w * log q + (n:ℝ)^2/q := by
  have pos : 0 < q := by linarith
  have m := (finite_bound hn h).trans (mul_le_mul_of_nonneg_left
    (tilted (n^2) w hq) (by positivity))
  have t := log_le_log (by positivity) m
  rw [log_pow,log_mul (by positivity) (by positivity),
    log_mul (x := q^w) (by positivity) (by positivity),log_pow,log_pow] at t
  push_cast at t
  have e : log (1+1/q) ≤ 1/q := by
    have f := log_le_sub_one_of_pos (by positivity : (0:ℝ) < 1+1/q)
    linarith
  rw [add_assoc]
  apply t.trans
  apply add_le_add_left
  apply add_le_add_left
  simpa [div_eq_mul_inv] using (mul_le_mul_of_nonneg_left e (sq_nonneg (n:ℝ)))

noncomputable def lower (n : ℕ) : ℝ :=
  let u := 1 + log (n:ℝ)
  1 + ((n:ℝ)*log 2 - log (180 * (n:ℝ)^4) - n/u) / log ((n:ℝ)*u)

theorem quantitative {n w : ℕ} (hn : 2 ≤ n) (hw : 0 < w)
    (h : (2:ℝ)^n ≤ 18 * log (alphabetSize n w)) : lower n ≤ w := by
  cases w with
  | zero => omega
  | succ w =>
    let u := 1 + log (n:ℝ)
    have npos : 1 < (n:ℝ) := by exact_mod_cast (show 1 < n by omega)
    have upos : 1 < u := lt_add_of_pos_right _ (log_pos npos)
    have hu : 0 < u := by linarith
    have nq : 1 < (n:ℝ)*u := one_lt_mul_of_lt_of_le npos upos.le
    have a := from_weight (by omega) nq h
    have e : (n:ℝ)^2 / ((n:ℝ)*u) = n/u := by field_simp; ring
    rw [e] at a
    have b : ((n:ℝ)*log 2 - log (180 * (n:ℝ)^4) - n/u) / log ((n:ℝ)*u) ≤ w :=
      (div_le_iff₀ (log_pos nq)).mpr (by linarith only [a])
    change 1 + _ ≤ ((w+1:ℕ):ℝ)
    push_cast
    rw [add_comm]
    exact add_le_add_right b 1

variable {n : ℕ} {R S : Type} [Fintype R] [Fintype S] [Nonempty S]

theorem average_width (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (good : average M p) :
    lower n ≤ Fintype.card S :=
  quantitative hn Fintype.card_pos (average_bound (by omega) M p hp unit quota good)

theorem pointwise_width (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (good : pointwise M p) :
    lower n ≤ Fintype.card S :=
  average_width hn M p hp unit quota (pointwise_average unit good)

#print axioms finite_bound
#print axioms average_width
#print axioms pointwise_width
end Reread
