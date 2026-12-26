import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic

/-! Explicit losses with the integer parameters of the first proof.
All logarithms in the bounds are to base two. -/

namespace PeakCost
open Real

private theorem two : (1:ℝ) < 2 := by norm_num

theorem slow {L : ℝ} (h : 256 ≤ L) :
    16 ≤ √L ∧ 1 ≤ logb 2 L ∧ logb 2 L + 4 ≤ √L := by
  have hp : 0 < L := by linarith
  have hs : 16 ≤ √L := by
    nlinarith only [h, sq_sqrt hp.le, sqrt_nonneg L]
  refine ⟨hs, ?_, ?_⟩
  · have hh := logb_le_logb_of_le two (show (0:ℝ) < 2 by norm_num) (show 2 ≤ L by linarith)
    rwa [logb_self_eq_one two] at hh
  have hs0 : 0 < √L := by positivity
  have hil : 1/2 ≤ log 2 := by
    have hi := log_le_sub_one_of_pos (show (0 : ℝ) < 2⁻¹ by norm_num)
    rw [log_inv] at hi
    linarith
  have hh : logb 2 (√L/16) ≤ 2 * (√L/16-1) := by
    rw [logb, div_le_iff₀ (log_pos two)]
    exact (log_le_sub_one_of_pos (by positivity)).trans
      (by nlinarith only [mul_le_mul_of_nonneg_left hil (show 0 ≤ √L/16-1 by linarith)])
  have h16 : logb 2 16 = 4 := by
    rw [show (16:ℝ) = 2^4 by norm_num, logb_pow, logb_self_eq_one two]
    norm_num
  rw [logb_div hs0.ne' (by norm_num), h16] at hh
  have he := logb_pow 2 (√L) 2
  rw [sq_sqrt hp.le] at he
  push_cast at he
  linarith

/-- The last bound counts every exceptional-slot factor and absorbs
the power from the marked orders. -/
theorem rounding {L : ℝ} (h : 256 ≤ L) {k R K d : ℕ}
    (hk : k = ⌊L/2 - 4*√L⌋₊) (hr : R = ⌈√(k:ℝ)⌉₊)
    (hK : K = k+k/R) (hd : d = K + ⌈logb 2 (2*(K:ℝ)+1)⌉₊) :
    2 ≤ k ∧ L/2-5*√L ≤ k ∧ (K:ℝ) ≤ L/2 ∧ (d:ℝ) ≤ L/2-√L ∧
    ((K + (2*k*(1+R)+1) : ℕ) : ℝ) ≤ 3*L*√L := by
  obtain ⟨hs, _, hl⟩ := slow h
  have hp : 0 < L := by linarith
  have ht : 16*√L ≤ L := by nlinarith only [hs, sq_sqrt hp.le]
  have hu : (k:ℝ) ≤ L/2 - 4*√L := by rw [hk]; exact Nat.floor_le (by linarith)
  have hw : L/2 - 4*√L < k+1 := by rw [hk]; exact Nat.lt_floor_add_one _
  have hk2 : 2 ≤ k := by exact_mod_cast (show (2:ℝ) ≤ k by linarith)
  have hk0 : 0 < (k:ℝ) := by linarith
  have hkL : √(k:ℝ) ≤ √L := sqrt_le_sqrt (by linarith)
  have hlow : √(k:ℝ) ≤ (R:ℝ) := by rw [hr]; exact Nat.le_ceil _
  have hhigh : (R:ℝ) < √L+1 := by
    rw [hr]
    exact (Nat.ceil_lt_add_one (sqrt_nonneg _)).trans_le (by linarith)
  have hi : ((k/R : ℕ) : ℝ) ≤ √(k:ℝ) := by
    have he : ((k/R : ℕ) : ℝ) * R ≤ k := by exact_mod_cast Nat.div_mul_le_self k R
    apply le_of_mul_le_mul_right _ (show 0 < √(k:ℝ) by positivity)
    rw [← sq, sq_sqrt hk0.le]
    exact (mul_le_mul_of_nonneg_left hlow (Nat.cast_nonneg _)).trans he
  have hKu : (K:ℝ) ≤ L/2 - 3*√L := by rw [hK, Nat.cast_add]; linarith
  refine ⟨hk2, by linarith, by linarith, ?_, ?_⟩
  · have hv : 1 ≤ 2*(K:ℝ)+1 := by simp
    have hz := Nat.ceil_lt_add_one (logb_nonneg two hv)
    have hg := logb_le_logb_of_le two (zero_lt_one.trans_le hv) (show 2*(K:ℝ)+1 ≤ L by linarith)
    rw [hd, Nat.cast_add]
    linarith
  · push_cast
    have h1 := mul_le_mul (show 2*(k:ℝ) ≤ L by linarith)
      (show 1+(R:ℝ) ≤ √L+2 by linarith) (by positivity) hp.le
    nlinarith only [h1, hKu, h, hs, mul_le_mul_of_nonneg_left hs hp.le]


noncomputable def price (m b : ℝ) (k R K : ℕ) : ℝ :=
  (m+1)*2^K*K.factorial*b^(2*k*(1+R)+1)

/-- An upper bound on the prefactor with exact factorial and powers. -/
private theorem prefactor {n L m b : ℝ} {k R K : ℕ}
    (hL : 256 ≤ L) (hl : logb 2 n = L) (hn : 0 < n)
    (hm : 0 < m) (hd : logb 2 m ≤ L/2-√L) (hb : b = 2*((K:ℝ)+1))
    (hK : (K:ℝ) ≤ L/2)
    (he : ((K + (2*k*(1+R)+1) : ℕ) : ℝ) ≤ 3*L*√L) :
    logb 2 (price m b k R K) ≤ 7*L*√L*logb 2 L := by
  obtain ⟨hs, ht, _⟩ := slow hL
  have hp : 0 < L := by linarith
  have hbp : 0 < b := by rw [hb]; positivity
  have hblog : logb 2 b ≤ 1+logb 2 L := by
    have hi := logb_le_logb_of_le two hbp (show b ≤ 2*L by linarith)
    rwa [logb_mul (by norm_num) hp.ne', logb_self_eq_one two] at hi
  have hm1 : m+1 ≤ n := by
    have hn2 : 2 ≤ n := (logb_le_logb two (by norm_num) hn).mp (by
      rw [logb_self_eq_one two, hl]; linarith)
    have h2m : 2*m ≤ n := (logb_le_logb two (by positivity) hn).mp (by
      rw [logb_mul (by norm_num) hm.ne', logb_self_eq_one two, hl]; linarith)
    linarith
  have hf : (2:ℝ)^K * K.factorial ≤ b^K := by
    have h0 : (K.factorial:ℝ) ≤ (K:ℝ)^K := by exact_mod_cast K.factorial_le_pow
    refine (mul_le_mul_of_nonneg_left h0 (by positivity : (0:ℝ) ≤ 2^K)).trans ?_
    rw [← mul_pow]
    exact pow_le_pow_left₀ (by positivity) (by linarith) K
  let l := K + (2*k*(1+R)+1)
  have hprice : price m b k R K ≤ n*b^l := by
    unfold price l
    rw [pow_add b K, mul_assoc (m+1), ← mul_assoc n]
    exact mul_le_mul_of_nonneg_right
      (mul_le_mul hm1 hf (by positivity) hn.le) (by positivity)
  refine (logb_le_logb_of_le two (by unfold price; positivity) hprice).trans ?_
  rw [logb_mul hn.ne' (by positivity), hl, logb_pow]
  have hmain : (l:ℝ)*logb 2 b ≤ 3*L*√L*(2*logb 2 L) :=
    mul_le_mul he (by linarith) (logb_nonneg two (by linarith)) (by positivity)
  have hlower : L ≤ L*√L*logb 2 L :=
    (le_mul_of_one_le_right hp.le (by linarith : 1 ≤ √L)).trans
      (le_mul_of_one_le_right (by positivity) ht)
  linarith only [hmain, hlower]

theorem budget {n L m b : ℝ} {k R K d : ℕ}
    (hn : 0 < n) (hl : logb 2 n = L) (hL : 256 ≤ L)
    (hk : k = ⌊L/2 - 4*√L⌋₊) (hr : R = ⌈√(k:ℝ)⌉₊)
    (hK : K = k+k/R) (hd : d = K + ⌈logb 2 (2*(K:ℝ)+1)⌉₊)
    (hm : m = 2^d) (hb : b = 2*((K:ℝ)+1)) :
    8 * (b * (m/n)) ≤ 1 ∧ ∀ B : ℝ,
      1 ≤ B * (price m b k R K * (8 * (b * (m/n)))^k) →
      (2:ℝ) ^ (L^2/4 - 10*L*√L*logb 2 L) ≤ B := by
  obtain ⟨hs, ht, hu⟩ := slow hL
  obtain ⟨_, hkl, hKu, hdu, he⟩ := rounding hL hk hr hK hd
  have hp : 0 < L := by linarith
  have hbp : 0 < b := by rw [hb]; positivity
  have hmp : 0 < m := by rw [hm]; positivity
  have hd' : logb 2 m ≤ L/2-√L := by
    rw [hm, logb_pow, logb_self_eq_one two, mul_one]
    exact hdu
  have hpre := prefactor hL hl hn hmp hd' hb hKu he
  let x := 8 * (b * (m/n))
  have hxp : 0 < x := by unfold x; positivity
  have h8 : logb 2 8 = 3 := by
    rw [show (8:ℝ) = 2^3 by norm_num, logb_pow, logb_self_eq_one two]
    norm_num
  have hx : logb 2 x ≤ -(L/2) := by
    have hi := logb_le_logb_of_le two hbp (show b ≤ 2*L by linarith)
    rw [logb_mul (by norm_num) hp.ne', logb_self_eq_one two] at hi
    unfold x
    rw [logb_mul (by norm_num) (by positivity), logb_mul hbp.ne' (by positivity),
      logb_div hmp.ne' hn.ne', hl, h8]
    linarith only [hu, hi, hd']
  refine ⟨(logb_le_logb two hxp zero_lt_one).mp (by rw [logb_one]; linarith), ?_⟩
  intro B hB
  have hpp : 0 < price m b k R K := by unfold price; positivity
  have hB0 : 0 < B := pos_of_mul_pos_left (zero_lt_one.trans_le hB) (by positivity)
  apply (le_logb_iff_rpow_le two hB0).mp
  have hprice := logb_nonneg two hB
  change 0 ≤ logb 2 (B * (price m b k R K * x^k)) at hprice
  rw [logb_mul hB0.ne' (by positivity), logb_mul hpp.ne' (by positivity),
    logb_pow] at hprice
  have h1 := mul_le_mul_of_nonneg_left hx (Nat.cast_nonneg (α := ℝ) k)
  have h2 := mul_le_mul_of_nonneg_right hkl (show 0 ≤ L/2 by positivity)
  have h3 := le_mul_of_one_le_right (show 0 ≤ L*√L by positivity) ht
  linarith only [hprice, hpre, h1, h2, h3, show 0 ≤ L*√L by positivity]

#print axioms slow
#print axioms rounding
#print axioms budget
end PeakCost
