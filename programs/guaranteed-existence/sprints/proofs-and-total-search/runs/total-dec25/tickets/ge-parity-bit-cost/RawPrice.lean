import Volume

/-! Quantitative mixed-query bound. W indexes possible answers to
the endpoint problem (or any smaller covering family of decoders).
Here n includes the initial residual. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
open Real
variable {t r d n H : ℕ}

theorem coarse {M V : ℝ} (m : 1 ≤ M) (v : 1 ≤ V)
    (a : 1 ≤ V * (3/4:ℝ)^t + M *
      ((((2:ℝ)^n-1) * V + 1) * (3/4)^(t-r-d/(H-2)))) :
    1 ≤ M * 2^(n+1) * V * (3/4)^(t-r-d/(H-2)) := by
  let u := (3/4:ℝ)^(t-r-d/(H-2))
  have decay : (3/4:ℝ)^t ≤ u :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) ((Nat.sub_le _ _).trans (Nat.sub_le _ _))
  have pos : 0 ≤ u := by unfold u; positivity
  have e : 0 ≤ V := zero_le_one.trans v
  have f : 0 ≤ M := zero_le_one.trans m
  have first : V * (3/4:ℝ)^t ≤ M * (V*u) :=
    (mul_le_mul_of_nonneg_left decay e).trans (le_mul_of_one_le_left (by positivity) m)
  have second : ((2:ℝ)^n-1)*V+1 ≤ 2^n*V := by linarith
  have last : V+2^n*V ≤ 2^(n+1)*V := by
    rw [pow_succ]
    have h := mul_le_mul_of_nonneg_right (one_le_pow₀ (n := n)
      (by norm_num : (1:ℝ) ≤ 2)) e
    linarith
  exact a.trans ((add_le_add first
    (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right second pos) f)).trans
      (by rw [← mul_add,← add_mul,mul_assoc M (2^(n+1)) V,mul_assoc M]
          exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right last pos) f))

theorem take_logs {M V : ℝ} {G : ℕ} (m : 0 < M) (v : 0 < V)
    (a : 1 ≤ M * 2^(n+1) * V * (3/4:ℝ)^G) :
    (2/5:ℝ) * G ≤ bits M + (n+1) + bits V := by
  have h := log_le_log (by norm_num) a
  rw [log_one,log_mul (by positivity) (by positivity),log_mul (by positivity) v.ne',
    log_mul m.ne' (by positivity),log_pow,log_pow,Nat.cast_add,Nat.cast_one,
    show log (3/4) = -log (4/3) by rw [← log_inv]; norm_num] at h
  have penalty := log_le_log (show (0:ℝ) < 2^2 by norm_num)
    (show (2:ℝ)^2 ≤ (4/3)^5 by norm_num)
  rw [log_pow,log_pow] at penalty
  norm_num at penalty
  have l2 : 0 < log 2 := log_pos (by norm_num)
  have c : (2/5:ℝ) * G * log 2 ≤ G * log (4/3) := by
    have := mul_le_mul_of_nonneg_left penalty (show 0 ≤ (G:ℝ) by positivity)
    linarith
  unfold bits
  apply le_of_mul_le_mul_right _ l2
  rw [add_mul,add_mul,div_mul_cancel₀ _ l2.ne',div_mul_cancel₀ _ l2.ne']
  linarith

theorem raw_price (size : 384 ≤ t) {W : Type} [Fintype W] [Nonempty W]
    (tree : W → View t → Mixed t n r d)
    (all : ∀ x : Instance t, ∃ w, good (eraseSite t) (rule t) x (result (tree w x.2) x.1)) :
    (39/160:ℝ)*t ≤ bits (Fintype.card W) + (n+1) + (2/5)*r + (256/5)*d/t := by
  let H := t/64
  have rad : 3 ≤ H := by unfold H; omega
  have m : 1 ≤ (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have v := volume_pos t H
  have h := take_logs (zero_lt_one.trans_le m) (zero_lt_one.trans_le v)
    (coarse m v (mixed_cover rad tree all))
  let j := d/(H-2)
  have ge : t ≤ (t-r-j) + r + j := by omega
  have nd : j*t ≤ 128*d := by
    calc
      _ ≤ j * (128 * (H-2)) := Nat.mul_le_mul_left _ (by unfold H; omega)
      _ = 128 * (j * (H-2)) := by ring
      _ ≤ 128*d := Nat.mul_le_mul_left _ (Nat.div_mul_le_self d (H-2))
  have tp : 0 < (t:ℝ) := by exact_mod_cast (show 0 < t by omega)
  have le : (j:ℝ) ≤ 128*d/t := (le_div_iff₀ tp).mpr (by exact_mod_cast nd)
  have e : (t:ℝ) ≤ ((t-r-j : ℕ) : ℝ) + r + j := by exact_mod_cast ge
  have hi : (2/5:ℝ) * ((t-r-j : ℕ) : ℝ) ≤
      bits (Fintype.card W) + (n+1) + (5/32)*t :=
    h.trans (add_le_add le_rfl (volume_bits t))
  rw [show (256/5:ℝ)*d/t = (2/5)*(128*d/t) by ring]
  linarith

#print axioms NameBits.raw_price
end
end NameBits
