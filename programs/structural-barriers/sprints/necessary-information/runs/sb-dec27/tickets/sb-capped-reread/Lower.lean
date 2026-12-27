import Bias

/-!
Use the logarithm estimate of sb-reread/Scale.lean at
c3d5a28b33a7af5513a99d3e753a6229c2467d1d when the row count is below
the table size. Use the degree-b binomial term of sb-path-intervals/
Scale.lean at eda226422d428139976991bdf2aaa2f9cef40f40 to solve for width.
-/

namespace CappedReread
open Real Finset FullRead Adaptive Reread

private theorem log_bound {x d : ℕ} (hx : 0 < x) (e : x ≤ 2^d) : log x ≤ (d:ℝ) := by
  have a := log_le_log (Nat.cast_pos.mpr hx) (Nat.cast_le (α := ℝ) |>.mpr e)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at a
  have b : log 2 ≤ 1 := by
    have h := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
    linarith
  exact a.trans (by simpa using mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) d))

private theorem report_cost {n k d : ℕ} (hn : 0 < n) (nd : n ≤ d) (hk : 1 ≤ k)
    (small : k+2 ≤ 2^(2*d)) :
    log (Fintype.card (Report n k)) ≤ 7 * (d:ℝ) * k := by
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

theorem row_bound {n k w : ℕ} (hn : 0 < n)
    (h : (2:ℝ)^n ≤ 18 * log (size n k w)) :
    (2:ℝ)^n ≤ 126 * (n:ℝ) * rows (n^2) k w := by
  let j := rows (n^2) k w
  by_cases large : 2^n ≤ j
  · have le : 2^n ≤ 126*n*j := large.trans
      (by simpa using Nat.mul_le_mul_right j (by omega : 1 ≤ 126*n))
    exact_mod_cast le
  · have pos : 1 ≤ j := Nat.mul_pos
      (Nat.mul_pos (by positivity) (Nat.succ_pos _)) (Nat.choose_pos (by omega))
    have small : j+2 ≤ 2^(2*n) := by
      have step : 2^(n+1) ≤ 2^(2*n) := Nat.pow_le_pow_right (by decide) (by omega)
      rw [Nat.pow_succ] at step
      omega
    have c := report_cost hn (le_refl n) pos small
    refine (h.trans (mul_le_mul_of_nonneg_left c (by norm_num : (0:ℝ) ≤ 18))).trans ?_
    unfold j
    exact le_of_eq (by ring)

theorem finite {n k w : ℕ} (hn : 0 < n)
    (h : (2:ℝ)^n ≤ 18 * log (size n k w)) :
    2^n ≤ 126 * n^3 * (k+1) * (w+(k+1)).choose (k+1) := by
  have h' := row_bound hn h
  have le : 2^n ≤ 126*n*rows (n^2) k w := by exact_mod_cast h'
  unfold rows allowance at le
  exact le.trans (le_of_eq (by ring))

theorem term {b t : ℕ} (hb : 0 < b) (ht : b ≤ t) :
    ((b:ℝ)/t)^b * t.choose b ≤ exp b := by
  let x : ℝ := (b:ℝ)/t
  have tp : (0:ℝ) < t := Nat.cast_pos.mpr (by omega)
  have xp : 0 < x := by unfold x; positivity
  have index : b ∈ range (t+1) := mem_range.mpr (by omega)
  calc
    _ ≤ (x+1)^t := by
      rw [add_pow]
      have h := single_le_sum (f := fun m => x^m * (1:ℝ)^(t-m) * t.choose m)
        (s := range (t+1)) (fun _ _ => by positivity) index
      simpa only [one_pow,mul_one,x] using h
    _ ≤ (exp x)^t := pow_le_pow_left₀ (by positivity) (add_one_le_exp x) _
    _ = exp b := by rw [← exp_nat_mul, show (t:ℝ)*x = b by unfold x; field_simp]

noncomputable def lower (n b : ℕ) : ℝ :=
  b * (exp (((n:ℝ)*log 2 - log (126*(n:ℝ)^3*b))/b - 1) - 1)

theorem extract {n b w : ℕ} (hn : 0 < n) (hb : 0 < b)
    (h : (2:ℝ)^n ≤ 126 * (n:ℝ)^3 * b * ((w+b).choose b : ℝ)) :
    lower n b ≤ w := by
  let t := w+b
  have bp : (0:ℝ) < b := Nat.cast_pos.mpr hb
  have tp : (0:ℝ) < t := Nat.cast_pos.mpr (by unfold t; omega)
  have ub : ((b:ℝ)/t)^b * 2^n ≤ 126*(n:ℝ)^3*b * exp b := by
    refine (mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ ((b:ℝ)/t)^b)).trans ?_
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (term hb (Nat.le_add_left b w)) (by positivity)
  have e := log_le_log (by positivity) ub
  rw [log_mul (by positivity) (by positivity), log_pow, log_pow,
      log_div bp.ne' tp.ne', log_mul (by positivity) (exp_pos _).ne', log_exp] at e
  have q : exp (((n:ℝ)*log 2 - log (126*(n:ℝ)^3*b))/b - 1) ≤ (t:ℝ)/b := by
    rw [← le_log_iff_exp_le (by positivity), log_div tp.ne' bp.ne']
    rw [sub_le_iff_le_add,div_le_iff₀ bp]
    linarith only [e]
  have g := (le_div_iff₀ bp).mp q
  dsimp only [t] at g
  rw [Nat.cast_add] at g
  unfold lower
  linarith only [g]

variable {n k : ℕ} {S R : Type} [Fintype S] [Fintype R]

theorem average_width (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (cap : ∀ r, (M r).limited k) (good : average M p) :
    lower n (k+1) ≤ Fintype.card S := by
  have f := finite hn (average_bound hn M p hp unit quota cap good)
  apply extract hn (Nat.succ_pos k)
  exact_mod_cast f

theorem pointwise_width (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (quota : ∀ r, (M r).budget) (cap : ∀ r, (M r).limited k) (good : pointwise M p) :
    lower n (k+1) ≤ Fintype.card S :=
  average_width hn M p hp unit quota cap (pointwise_average unit good)

#print axioms finite
#print axioms average_width
#print axioms pointwise_width
end CappedReread
