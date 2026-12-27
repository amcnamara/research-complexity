import Bound

/-!
Isolate the width from the finite report bound by retaining the
degree b term of a binomial expansion. Logs are natural.
-/

namespace PathIntervals
open Real Finset Adaptive FullRead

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
  b * (exp (((n:ℝ)*log 2 - log (468*(n:ℝ)^2))/b - 1) - 1)

theorem extract {n b w : ℕ} (hn : 0 < n) (hb : 0 < b)
    (h : (2:ℝ)^n ≤ 468 * (n:ℝ)^2 * ((w+b).choose b : ℝ)) :
    lower n b ≤ w := by
  let t := w+b
  have bp : (0:ℝ) < b := Nat.cast_pos.mpr hb
  have tp : (0:ℝ) < t := Nat.cast_pos.mpr (by unfold t; omega)
  have ub : ((b:ℝ)/t)^b * 2^n ≤ 468*(n:ℝ)^2 * exp b := by
    refine (mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ ((b:ℝ)/t)^b)).trans ?_
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (term hb (Nat.le_add_left b w)) (by positivity)
  have e := log_le_log (by positivity) ub
  rw [log_mul (by positivity) (by positivity), log_pow, log_pow,
      log_div bp.ne' tp.ne', log_mul (by positivity) (exp_pos _).ne', log_exp] at e
  have q : exp (((n:ℝ)*log 2 - log (468*(n:ℝ)^2))/b - 1) ≤ (t:ℝ)/b := by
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
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped k) (good : average M p) :
    lower n (k+1) ≤ Fintype.card S :=
  extract hn (Nat.succ_pos k) (average_count hn M p hp unit fresh cap good)

theorem pointwise_width (hn : 0 < n) (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped k) (good : pointwise M p) :
    lower n (k+1) ≤ Fintype.card S :=
  extract hn (Nat.succ_pos k) (pointwise_count hn M p hp unit fresh cap good)

#print axioms average_width
#print axioms pointwise_width
end PathIntervals
