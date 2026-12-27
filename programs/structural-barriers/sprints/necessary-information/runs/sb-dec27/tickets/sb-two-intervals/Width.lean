import Score

/-!
Explicit finite inequalities for the two width conventions.
-/

namespace TwoIntervals
open Real FullRead Finset

private theorem bit : log 2 ≤ 1 := by
  have h := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
  linarith

private theorem twice {n : ℕ} (hn : 0 < n) : 2*n ≤ 2^n := by
  change 1 ≤ n at hn
  induction n,hn using Nat.le_induction with
  | base => decide
  | succ n _ ih => rw [pow_succ]; omega

private theorem log_code {x d : ℕ} (pos : 0 < x) (small : x ≤ 2^d) :
    log (x:ℝ) ≤ d := by
  have a := log_le_log (Nat.cast_pos.mpr pos) (Nat.cast_le (α := ℝ) |>.mpr small)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at a
  exact a.trans (by simpa using mul_le_mul_of_nonneg_left bit (Nat.cast_nonneg (α := ℝ) d))

theorem exit_bits {n w : ℕ} (hn : 2 ≤ n) (hw : 0 < w) (small : w ≤ 2^n) :
    log (exits n w) ≤ 3 * (n:ℝ) * w := by
  have lim : len n+1 ≤ 2^(n+2) := by
    have := twice (n := n) (by omega)
    unfold len
    rw [pow_succ,pow_succ]; omega
  have a := log_code hw small
  have b := log_code (by omega) lim
  push_cast at b
  have h : log ((len n+1:ℕ):ℝ) + log w ≤ 3*n := by
    push_cast
    have nn : (2:ℝ) ≤ n := by exact_mod_cast hn
    linarith only [a,b,nn]
  unfold exits
  rw [Nat.cast_pow,Nat.cast_mul,log_pow,log_mul (by positivity) (by positivity),mul_comm]
  exact mul_le_mul_of_nonneg_right h (Nat.cast_nonneg _)

theorem frame_bits {n w : ℕ} (hn : 2 ≤ n) (hw : 0 < w) (small : w ≤ 2^n) :
    log (frames n w) ≤ 6 * (n:ℝ) * w := by
  have x : 0 < exits n w := by unfold exits; positivity
  have h := exit_bits hn hw small
  have b : (w:ℝ)*log 2 ≤ w := by
    simpa using mul_le_mul_of_nonneg_left bit (Nat.cast_nonneg (α := ℝ) w)
  have c := mul_le_mul_of_nonneg_left b (by positivity : (0:ℝ) ≤ 2*n+1)
  have d : (w:ℝ) ≤ n*w := by
    simpa using mul_le_mul_of_nonneg_right
      (show (1:ℝ) ≤ n by exact_mod_cast (show 1 ≤ n by omega)) (Nat.cast_nonneg (α := ℝ) w)
  unfold frames
  rw [Nat.cast_mul,log_mul (by positivity) (by positivity),Nat.cast_pow,Nat.cast_pow,
    log_pow,log_pow]
  push_cast
  linarith only [c,d,h]

theorem report_bits {n w : ℕ} (hn : 2 ≤ n) (hw : 0 < w) (small : w ≤ 2^n) :
    log (reports n w) ≤ 12 * (n:ℝ) * w^2 := by
  have x : 0 < frames n w := by unfold frames exits; positivity
  have h := frame_bits hn hw small
  have a := mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) w)
  have b := mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ w by exact_mod_cast hw)
    (by positivity : (0:ℝ) ≤ 6*n*w)
  unfold reports
  rw [Nat.cast_mul,Nat.cast_pow,log_mul (by positivity) (by positivity),log_pow]
  linarith only [h,a,b]

variable {n : ℕ} {S R : Type} [Fintype S] [Nonempty S] [Fintype R]

theorem adaptive_average (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.average M p)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped 2) :
    2^n ≤ 216 * n * Fintype.card S ^ 2 := by
  have hw := Fintype.card_pos (α := S)
  by_cases small : Fintype.card S ≤ 2^n
  · have h := adaptive_alphabet M p hp unit good fresh cap
    have b := report_bits hn hw small
    have t : (2:ℝ)^n ≤ 216*(n:ℝ)*Fintype.card S^2 := by linarith only [h,b]
    exact_mod_cast t
  · have a : 1 ≤ 216*n := by omega
    have b := Nat.mul_le_mul_right (Fintype.card S^2) a
    rw [one_mul] at b
    exact (Nat.le_of_not_ge small).trans
      ((Nat.le_self_pow (by decide : 2 ≠ 0) _).trans b)

theorem fixed_average (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.average M p)
    (starts : ∀ r, ∃ t u, (M r).Fixed t u) :
    2^n ≤ 108 * n * Fintype.card S := by
  have hw := Fintype.card_pos (α := S)
  by_cases small : Fintype.card S ≤ 2^n
  · have h := fixed_alphabet M p hp unit good starts
    rw [Nat.cast_pow,log_pow] at h
    norm_num at h
    have b := exit_bits hn hw small
    have t : (2:ℝ)^n ≤ 108*(n:ℝ)*Fintype.card S := by linarith only [h,b]
    exact_mod_cast t
  · have b := Nat.mul_le_mul_right (Fintype.card S) (by omega : 1 ≤ 108*n)
    rw [one_mul] at b
    omega

theorem adaptive_width (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.pointwise M p)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped 2) :
    2^n ≤ 216 * n * Fintype.card S ^ 2 :=
  adaptive_average hn M p hp unit (Adaptive.pointwise_average unit good) fresh cap

theorem fixed_width (hn : 2 ≤ n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.pointwise M p)
    (starts : ∀ r, ∃ t u, (M r).Fixed t u) :
    2^n ≤ 108 * n * Fintype.card S :=
  fixed_average hn M p hp unit (Adaptive.pointwise_average unit good) starts

#print axioms adaptive_average
#print axioms fixed_average
#print axioms adaptive_width
#print axioms fixed_width
end TwoIntervals
