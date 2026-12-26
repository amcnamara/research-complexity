import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace PivotalCheck
open Finset

/-- u ones and v zeros occur before the current insertion. The s
remaining specified bits have their original fair distribution. -/
noncomputable def mass (u v s : ℕ) (t : ℝ) :=
  (1/2+t)^u * (1/2-t)^v * (1/2)^s

theorem crossing (u v s : ℕ) (t : ℝ) :
    mass u v s t * mass u v s (-t) =
      (mass u v s 0)^2 * (1 - 4*t^2)^(u+v) := by
  have pair : (1/2+t)*(1/2-t) = (1/2 : ℝ)^2 * (1-4*t^2) := by ring
  unfold mass
  simp only [add_zero, sub_zero, sub_neg_eq_add, ← sub_eq_add_neg]
  rw [mul_mul_mul_comm, mul_mul_mul_comm ((1/2+t)^u), ← mul_pow, ← mul_pow,
      mul_comm (1/2-t) (1/2+t), pair, mul_pow, mul_pow, pow_add]
  simp only [mul_pow, ← pow_mul, Nat.mul_comm 2]
  ring

/-- Bound one tagged fair pattern by a weighted sum at two mixed biases.
No uniform shift of the whole support or integration is needed. -/
theorem mark (u v s : ℕ) {t a : ℝ} (ht : 0 ≤ t) (hm : t ≤ 1/4)
    (width : 4 * ((u+v : ℕ) : ℝ) * t^2 ≤ 1/2) :
    a * mass u v s 0 ≤ mass u v s t + a^2 * mass u v s (-t) := by
  have base : -2 ≤ -4*t^2 := by nlinarith
  have factor : (1 : ℝ) ≤ 4*(1-4*t^2)^(u+v) := by
    have h := one_add_mul_le_pow (a := -4*t^2) base (u+v)
    rw [sub_eq_add_neg, ← neg_mul]
    linarith
  have pos : 0 ≤ mass u v s t := by
    have : 0 ≤ 1/2-t := by linarith
    unfold mass
    positivity
  have neg : 0 ≤ mass u v s (-t) := by
    have : 0 ≤ 1/2+(-t) := by linarith
    have : 0 ≤ 1/2-(-t) := by linarith
    unfold mass
    positivity
  apply le_of_sq_le_sq _ (by positivity)
  have h := mul_le_mul_of_nonneg_left factor (sq_nonneg (mass u v s 0))
  have cmp : (mass u v s 0)^2 ≤ 4 * (mass u v s t * mass u v s (-t)) := by
    rw [crossing]
    linarith
  linarith [mul_le_mul_of_nonneg_left cmp (sq_nonneg a),
    sq_nonneg (mass u v s t - a^2 * mass u v s (-t))]

variable {ι : Type}

noncomputable def total (S : Finset ι) (u v s : ι → ℕ) (t : ℝ) :=
  ∑ j ∈ S, mass (u j) (v j) (s j) t

/-- L i is expected loss when only the first i bits have shifted.
S i lists positive derivative patterns, tagged by the required output.
The cap is on the sum over outputs at one step, even when the mixed law
is different at the next step. -/
theorem initial_loss (m : ℕ) (L : ℕ → ℝ)
    (S : ℕ → Finset ι) (u v s : ℕ → ι → ℕ)
    {M t b : ℝ} (dimension : (m : ℝ) ≤ 2*M)
    (ht : 0 ≤ t) (hm : t ≤ 1/4) (hb : 0 ≤ b)
    (width : ∀ i ∈ range m, ∀ j ∈ S i,
       4 * ((u i j + v i j : ℕ) : ℝ) * t^2 ≤ 1/2)
    (fair : b*M/16 ≤ ∑ i ∈ range m, total (S i) (u i) (v i) (s i) 0)
    (cap : ∀ i ∈ range m, total (S i) (u i) (v i) (s i) (-t) ≤ 2)
    (step : ∀ i ∈ range m, L i - L (i+1) = t * total (S i) (u i) (v i) (s i) t)
    (last : 0 ≤ L m) :
    t*b^2*M/4096 ≤ L 0 := by
  have single (i : ℕ) (hi : i ∈ range m) :
      t * (b/128) * total (S i) (u i) (v i) (s i) 0 ≤
      L i - L (i+1) + t * (b/128)^2 * 2 := by
    have h := sum_le_sum (s := S i) fun j hj =>
      mark (u i j) (v i j) (s i j) (a := b/128) ht hm (width i hi j hj)
    rw [← mul_sum, sum_add_distrib, ← mul_sum] at h
    rw [step i hi]
    have hc := cap i hi
    unfold total at *
    linarith [mul_le_mul_of_nonneg_left h ht,
      mul_le_mul_of_nonneg_left hc (mul_nonneg ht (sq_nonneg (b/128)))]
  have all := sum_le_sum (s := range m) single
  rw [← mul_sum, sum_add_distrib, sum_range_sub', sum_const, card_range, nsmul_eq_mul] at all
  linarith [mul_le_mul_of_nonneg_left fair (show 0 ≤ t*(b/128) by positivity),
    mul_le_mul_of_nonneg_right dimension (show 0 ≤ t*(b/128)^2*2 by positivity)]

#print axioms crossing
#print axioms mark
#print axioms initial_loss
end PivotalCheck
