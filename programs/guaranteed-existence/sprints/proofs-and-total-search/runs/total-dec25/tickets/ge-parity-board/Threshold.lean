import Count

open Finset Real
open scoped Classical
noncomputable section
namespace BoardReplication

/-! Uniform control of the permanent estimate, including columns of size one. -/

lemma factorial_bounds {a : ℕ} (h : 0 < a) :
    (a : ℝ) * log a - a + 1 ≤ log (a.factorial : ℝ) ∧
    log (a.factorial : ℝ) ≤ (a : ℝ) * log a - a + 1 + log a := by
  induction a with
  | zero => omega
  | succ a ih =>
    by_cases hz : a = 0
    · subst a
      norm_num
    have ha : 0 < (a : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hz)
    have hb : 0 < (a : ℝ) + 1 := by positivity
    have hf : 0 < (a.factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
    obtain ⟨lo,up⟩ := ih (Nat.pos_of_ne_zero hz)
    have p := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos hb ha)) ha.le
    have q := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos ha hb)) hb.le
    rw [log_div hb.ne' ha.ne', sub_mul (_ / _) 1 _, div_mul_cancel₀ _ ha.ne'] at p
    rw [log_div ha.ne' hb.ne', sub_mul (_ / _) 1 _, div_mul_cancel₀ _ hb.ne'] at q
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, log_mul hb.ne' hf.ne']
    constructor <;> linarith

lemma rate_upper {a : ℕ} (h : 0 < a) :
    rate a ≤ log a - 1 + (1 + log a) / a := by
  have ha : 0 < (a : ℝ) := Nat.cast_pos.mpr h
  rw [rate, div_le_iff₀ ha, add_mul, div_mul_cancel₀ _ ha.ne']
  linarith [(factorial_bounds h).2]

/-- Take a tangent at n/2 after absorbing the log factorial remainder
    inside the logarithm. This step is uniform in the column size. -/
lemma column_cost {a : ℕ} {n : ℝ} (hn : 0 < n) (ha : 1 ≤ a) (hmax : (a : ℝ) ≤ 2*n) :
    n * rate a ≤ n * (log n - log 2 - 2) + 2 * a + 2 * exp 1 * (1 + log (2*n)) := by
  have h : 0 < a := ha
  have hp : 0 < (a : ℝ) := Nat.cast_pos.mpr h
  let z := (1 + log a) / a
  have hlow : 0 ≤ z :=
    div_nonneg (by linarith [log_nonneg (x := (a:ℝ)) (by exact_mod_cast ha)]) hp.le
  have hhigh : z ≤ 1 := (div_le_iff₀ hp).mpr (by linarith [log_le_sub_one_of_pos hp])
  have grow : exp z ≤ 1 + exp 1 * z := by
    have t := mul_le_mul_of_nonneg_left (add_one_le_exp (-z)) (exp_pos z).le
    rw [← exp_add, add_neg_cancel, exp_zero] at t
    linarith [mul_le_mul_of_nonneg_right (exp_monotone hhigh) hlow]
  have bound : (a:ℝ) * exp z ≤ a + exp 1 * (1 + log (2*n)) := by
    calc
      _ ≤ (a:ℝ) * (1 + exp 1 * z) := mul_le_mul_of_nonneg_left grow hp.le
      _ = a + exp 1 * (1 + log a) := by
        rw [mul_add, mul_one, mul_left_comm, show (a:ℝ) * z = _ from
          mul_div_cancel₀ (1 + log a) hp.ne']
      _ ≤ _ := by
        gcongr
  have ht := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos
    (show 0 < 2 * ((a:ℝ) * exp z) / n by positivity)) hn.le
  rw [log_div (by positivity) hn.ne', log_mul (by norm_num) (by positivity),
    log_mul hp.ne' (exp_pos z).ne', log_exp, sub_mul (_ / _) 1 _, div_mul_cancel₀ _ hn.ne'] at ht
  have hc : n * rate a ≤ n * (log a - 1 + z) :=
    mul_le_mul_of_nonneg_left (rate_upper h) hn.le
  linarith

lemma estimate {C : Type*} [Fintype C] (a : C → ℕ) (D : ℕ) (L : ℝ)
    (hn : 0 < Fintype.card C) (ha : ∀ j, 1 ≤ a j ∧ a j ≤ 2 * Fintype.card C)
    (hs : (∑ j, a j) ≤ D)
    (hl : 2 * log ((Fintype.card C).factorial : ℝ) ≤
        L + (∑ j, rate (a j)) + Fintype.card C * rate (2 * Fintype.card C)) :
    (Fintype.card C : ℝ)^2 + 2 * Fintype.card C ≤ 2 * D +
      Fintype.card C * (L + (1/2 + 2 * exp 1) * (1 + log (2 * Fintype.card C))) := by
  let n : ℕ := Fintype.card C
  have hp : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  have cost := sum_le_sum (s := univ) fun j _ =>
    column_cost hp (ha j).1 (by exact_mod_cast (ha j).2)
  rw [← mul_sum, sum_add_distrib, sum_add_distrib, sum_const, sum_const, card_univ,
    nsmul_eq_mul, nsmul_eq_mul, ← mul_sum, ← Nat.cast_sum] at cost
  have deg : ((∑ j, a j : ℕ) : ℝ) ≤ D := Nat.cast_le.mpr hs
  have low := mul_le_mul_of_nonneg_left (factorial_bounds hn).1 hp.le
  have given := mul_le_mul_of_nonneg_left hl hp.le
  have high := rate_upper (show 0 < 2 * n by omega)
  rw [Nat.cast_mul, Nat.cast_ofNat] at high
  have dummy := mul_le_mul_of_nonneg_left high (show 0 ≤ 2 * (n : ℝ) by positivity)
  rw [mul_add, mul_div_cancel₀ _ (by positivity)] at dummy
  have extras := mul_le_mul_of_nonneg_left dummy hp.le
  have expand := log_mul (by norm_num : (2:ℝ) ≠ 0) hp.ne'
  rw [expand] at cost extras ⊢
  dsimp only [n] at *
  linarith only [low, given, cost, deg, extras]

/-- Twice as many rows. The degree includes every distinct fixed cell in each
    nonzero term. The log uses the absolute mass of that same signed list. -/
theorem board_threshold {I C R : Type*} [Fintype C] [Fintype R]
    [DecidableEq C] [DecidableEq R] (s : Finset I) (c : I → ℝ)
    (P Z : I → Finset (R × C)) (tag : I → Option R) (D : ℕ)
    (hn : 0 < Fintype.card C) (m : Fintype.card R = 2 * Fintype.card C)
    (ok : ∀ j ∈ s, legal (P j) (Z j) (tag j))
    (degree : ∀ j ∈ s, c j ≠ 0 → (P j ∪ Z j).card ≤ D)
    (identity : ∀ X, ∑ j ∈ s, c j * value (P j) (Z j) X = 1) :
    (Fintype.card C : ℝ)^2 + 2 * Fintype.card C ≤ 2 * D +
      Fintype.card C * (log (∑ j ∈ s, |c j|) +
        (1/2 + 2 * exp 1) * (1 + log (2 * Fintype.card C))) := by
  obtain ⟨a,ha,hs,hl⟩ := profile s c P Z tag D m ok degree identity
  exact estimate a D _ hn ha hs hl

#print axioms factorial_bounds
#print axioms column_cost
#print axioms estimate
#print axioms board_threshold

/-- A constant depending only on the assumed polynomial mass bound. -/
def loss (B k : ℝ) : ℝ :=
  let b := 1/2 + 2 * exp 1
  (k + b + (log B + b * (1 + log 2)) / log 2) / 2

theorem polynomial_threshold {I C R : Type*} [Fintype C] [Fintype R]
    [DecidableEq C] [DecidableEq R] (s : Finset I) (c : I → ℝ)
    (P Z : I → Finset (R × C)) (tag : I → Option R) (D : ℕ)
    (hn : 2 ≤ Fintype.card C) (m : Fintype.card R = 2 * Fintype.card C)
    (ok : ∀ j ∈ s, legal (P j) (Z j) (tag j))
    (degree : ∀ j ∈ s, c j ≠ 0 → (P j ∪ Z j).card ≤ D)
    (identity : ∀ X, ∑ j ∈ s, c j * value (P j) (Z j) X = 1)
    (B k : ℝ) (hB : 1 ≤ B)
    (small : (∑ j ∈ s, |c j|) ≤ B * (Fintype.card C : ℝ) ^ k) :
    (Fintype.card C : ℝ)^2 / 2 - loss B k * Fintype.card C * log (Fintype.card C) ≤ D := by
  let n : ℝ := Fintype.card C
  have hn' : 0 < Fintype.card C := by omega
  have h2 : 2 ≤ n := by dsimp only [n]; exact_mod_cast hn
  have hp : 0 < n := Nat.cast_pos.mpr hn'
  have hm : 0 < ∑ j ∈ s, |c j| := by
    refine sum_pos' (fun _ _ => abs_nonneg _) ?_
    by_contra h
    have e : ∀ j ∈ s, c j = 0 :=
      fun j hj => by_contra fun hh => h ⟨j,hj,abs_pos.mpr hh⟩
    have he := identity ∅
    rw [sum_eq_zero (fun j hj => by rw [e j hj, zero_mul])] at he
    exact zero_ne_one he
  have sml : log (∑ j ∈ s, |c j|) ≤ log B + k * log n := by
    have u := log_le_log hm small
    rw [log_mul (by linarith : B ≠ 0) (rpow_pos_of_pos hp k).ne', log_rpow hp] at u
    exact u
  let b := 1/2 + 2 * exp 1
  have l2 : 0 < log 2 := log_pos (by norm_num)
  have hb : 0 ≤ log B + b * (1 + log 2) := by
    have : 0 ≤ log B := log_nonneg hB
    dsimp [b]
    positivity
  have residual := mul_le_mul_of_nonneg_left (log_le_log (by norm_num) h2)
    (div_nonneg hb l2.le)
  rw [div_mul_cancel₀ _ l2.ne'] at residual
  have h : log (∑ j ∈ s, |c j|) + b * (1 + log (2*n)) ≤ 2 * loss B k * log n := by
    rw [log_mul (by norm_num) hp.ne']
    change _ ≤ 2 * ((k + b + (log B + b * (1 + log 2)) / log 2) / 2) * log n
    linarith only [residual, sml]
  have result := board_threshold s c P Z tag D hn' m ok degree identity
  have step := mul_le_mul_of_nonneg_left h hp.le
  dsimp only [b,n] at step hp
  linarith only [result,step,hp]

#print axioms polynomial_threshold

end BoardReplication
