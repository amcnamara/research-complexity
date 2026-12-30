import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Data.Complex.ExponentialBounds

/- Scalar passage to the logarithmic statement. The geometric input in
   positive dimension is the proper-face estimate with harmonic factor ≤ 1. -/
open Finset Real
namespace ImageFaces
noncomputable section

def V (s t : ℕ) : ℝ :=
  ↑((s - (t+1)/2).choose (s-t)) + ↑((s - (t+2)/2).choose (s-t))

private theorem term {x : ℝ} {i n : ℕ} (hx : 0 ≤ x) (hi : i ≤ n) :
    x^i * (n.choose i : ℝ) ≤ (x+1)^n := by
  rw [add_pow]
  simp_rw [one_pow, mul_one]
  exact single_le_sum (f := fun j => x^j * (n.choose j : ℝ))
    (fun _ _ => by positivity) (mem_range.mpr (Nat.lt_succ_of_le hi))

private theorem tilt {s t : ℕ} (ht : t ≤ s) :
    V s t ^ 2 * 4^(s-t) ≤ 4 * 3^(2*s-t) := by
  let p := s - (t+1)/2
  have hm : (((s-(t+2)/2).choose (s-t)) : ℝ) ≤ p.choose (s-t) := by
    exact_mod_cast Nat.choose_le_choose (s-t) (show s-(t+2)/2 ≤ p by unfold p; omega)
  have h : 2^(s-t) * V s t ≤ 2 * 3^p := by
    have hterm := term (x := 2) (by norm_num) (show s-t ≤ p by unfold p; omega)
    rw [show (2:ℝ) + 1 = 3 by norm_num] at hterm
    have hV : V s t ≤ 2 * (p.choose (s-t) : ℝ) := by
      change (p.choose (s-t) : ℝ) + _ ≤ _
      linarith only [hm]
    linarith only [hterm, mul_le_mul_of_nonneg_left hV (by positivity : (0:ℝ) ≤ 2^(s-t))]
  calc
    _ = (2^(s-t) * V s t)^2 := by
      rw [mul_pow, ← pow_mul, mul_comm (s-t), pow_mul]; ring
    _ ≤ (2 * (3:ℝ)^p)^2 := by
      apply pow_le_pow_left₀ _ h
      unfold V
      positivity
    _ = 4 * (3:ℝ)^(p*2) := by rw [pow_mul]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 3) (by unfold p; omega)) (by norm_num)

theorem balanced_tilt {s d h r : ℕ} (hd : d ≤ s) (hh : h ≤ s) (bal : d+h = s+r) :
    (V s d * V s h)^2 ≤ 16 * (27/4)^s * (4/3)^r := by
  have H := mul_le_mul (tilt hd) (tilt hh) (by positivity) (by positivity)
  rw [mul_mul_mul_comm, ← mul_pow, ← pow_add, show s-d+(s-h) = s-r by omega,
    mul_mul_mul_comm (4:ℝ) _ 4, ← pow_add, show 2*s-d+(2*s-h) = 3*s-r by omega] at H
  apply le_of_mul_le_mul_right _ (by positivity : (0:ℝ) < 4^(s-r))
  refine H.trans_eq ?_
  have e₁ : (4:ℝ)^(s-r) * 4^r = 4^s := by rw [← pow_add, Nat.sub_add_cancel (by omega)]
  have e₂ : (3:ℝ)^(3*s-r) * 3^r = 27^s := by
    rw [← pow_add, Nat.sub_add_cancel (by omega), pow_mul]; norm_num
  rw [div_pow, div_pow]
  field_simp
  rw [← e₂, ← e₁]
  ring

theorem allowance {a s r D : ℕ} (hD : 0 < D) (hs : s ≤ a+1) (hr : r < D) :
    ((s+r).choose r : ℝ) ≤ 3^D * (1 + (a:ℝ)/D)^D := by
  let x := (D:ℝ) / (a+D:ℝ)
  let y := 1 + (a:ℝ)/D
  have hx : 0 < x := by unfold x; positivity
  have hy : 1 ≤ y := by unfold y; exact le_add_of_nonneg_right (by positivity)
  have hxy : x * y = 1 := by unfold x y; field_simp; ring
  have h3 : exp 1 ≤ 3 := by linarith [exp_one_lt_d9]
  have hb : x^r * ((s+r).choose r : ℝ) ≤ 3^D := by
    calc
      _ ≤ (x+1)^(s+r) := term hx.le (by omega)
      _ ≤ (exp x)^(s+r) := pow_le_pow_left₀ (by positivity) (add_one_le_exp x) _
      _ ≤ (exp x)^(a+D) := pow_le_pow_right₀ (one_le_exp hx.le) (by omega)
      _ = (exp 1)^D := by
        rw [← exp_nat_mul, ← exp_nat_mul, Nat.cast_add, mul_one]
        unfold x
        rw [mul_div_cancel₀ _ (by positivity : (a+D:ℝ) ≠ 0)]
      _ ≤ _ := pow_le_pow_left₀ (exp_pos _).le h3 _
  calc
    _ = x^r * ((s+r).choose r : ℝ) * y^r := by
      rw [mul_right_comm, ← mul_pow, hxy, one_pow, one_mul]
    _ ≤ 3^D * y^D := mul_le_mul hb (pow_le_pow_right₀ hy hr.le)
      (pow_nonneg (zero_le_one.trans hy) _) (by positivity)

private theorem absorb {D : ℕ} (hd : 2 ≤ D) :
    81 * ((27:ℝ)/4) * (4/3)^(D-1) * 9^D ≤ 256^D := by
  induction D, hd using Nat.le_induction with
  | base => norm_num
  | succ D h ih =>
    calc
      _ = (81 * ((27:ℝ)/4) * (4/3)^(D-1) * 9^D) * 12 := by
        rw [show D+1-1 = D-1+1 by omega, pow_succ, pow_succ]
        ring
      _ ≤ 256^D * 256 := mul_le_mul ih (by norm_num) (by norm_num) (by positivity)
      _ = _ := (pow_succ _ _).symm

theorem fourth {s d h r a D : ℕ} {N : ℝ}
    (hd : d ≤ s) (hh : h ≤ s) (bal : d+h = s+r)
    (hD : 2 ≤ D) (hs : s ≤ a+1) (hr : r < D) (hn : 3 ≤ N)
    (face : (N-1)^2 ≤ V s d * V s h * (s+r).choose r) :
    N^4 ≤ (27/4)^a * (1 + (a:ℝ)/D)^(2*D) * 256^D := by
  let y := 1 + (a:ℝ)/D
  have hy : 0 < y := by unfold y; positivity
  have b₁ := balanced_tilt hd hh bal
  have b₂ := pow_le_pow_left₀ (Nat.cast_nonneg _) (allowance (by omega) hs hr) 2
  have b₃ : (V s d * V s h)^2 ≤ 16 * (27/4)^(a+1) * (4/3)^(D-1) :=
    b₁.trans (mul_le_mul
      (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) hs) (by norm_num))
      (pow_le_pow_right₀ (by norm_num) (by omega)) (by positivity) (by positivity))
  have b₄ := pow_le_pow_left₀ (sq_nonneg _) face 2
  rw [mul_pow] at b₄
  calc
    _ ≤ (3/2 * (N-1))^4 := pow_le_pow_left₀ (by linarith) (by linarith) _
    _ = (3/2)^4 * ((N-1)^2)^2 := by ring
    _ ≤ (3/2)^4 * ((16 * (27/4)^(a+1) * (4/3)^(D-1)) * (3^D * y^D)^2) :=
      mul_le_mul_of_nonneg_left (b₄.trans (mul_le_mul b₃ b₂ (by positivity)
        (by positivity))) (by norm_num)
    _ = (27/4)^a * y^(2*D) * (81 * (27/4) * (4/3)^(D-1) * 9^D) := by
      have h39 : ((3:ℝ)^D)^2 = 9^D := by
        rw [← pow_mul, mul_comm D 2, pow_mul]; norm_num
      rw [pow_succ ((27:ℝ)/4) a, mul_pow (3^D:ℝ) (y^D), h39, ← pow_mul y, mul_comm D 2]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (absorb hD) (by positivity)

def lg (x : ℝ) : ℝ := log x / log 2

theorem scale {a D : ℕ} {N : ℝ} (hn : 0 < N)
    (H : N^4 ≤ (27/4)^a * (1 + (a:ℝ)/D)^(2*D) * 256^D) :
    lg N ≤ (1/4) * lg (27/4) * a + D/2 * lg (1 + (a:ℝ)/D) + 2*D := by
  have hb := log_le_log (by positivity) H
  rw [log_pow, log_mul (by positivity) (by positivity),
    log_mul (by positivity) (by positivity), log_pow, log_pow, log_pow,
    show (256:ℝ) = 2^8 by norm_num, log_pow] at hb
  push_cast at hb
  have hp : 0 < log 2 := log_pos (by norm_num)
  unfold lg
  rw [div_le_iff₀ hp, add_mul, add_mul,
    mul_right_comm _ (a:ℝ) (log 2), mul_assoc (1/4:ℝ),
    div_mul_cancel₀ _ hp.ne', mul_assoc ((D:ℝ)/2),
    div_mul_cancel₀ _ hp.ne']
  linarith only [hb]

theorem small {a D : ℕ} {N : ℝ} (hD : 1 ≤ D) (hn : 0 < N) (h : N ≤ 3) :
    lg N ≤ (1/4) * lg (27/4) * a + D/2 * lg (1 + (a:ℝ)/D) + 2*D := by
  apply scale hn
  have h₁ : (1:ℝ) ≤ (27/4)^a := one_le_pow₀ (by norm_num)
  have h₂ : (1:ℝ) ≤ (1 + (a:ℝ)/D)^(2*D) := one_le_pow₀ (by
    exact le_add_of_nonneg_right (by positivity))
  have h₃ := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 256) hD
  exact (pow_le_pow_left₀ hn.le h 4).trans
    (le_trans (by norm_num : (3:ℝ)^4 ≤ 1 * 1 * 256^1)
      (mul_le_mul (mul_le_mul h₁ h₂ zero_le_one (by positivity)) h₃
        (by positivity) (by positivity)))

#print axioms fourth
#print axioms scale
#print axioms small

#print axioms balanced_tilt
#print axioms allowance

end
end ImageFaces
