import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace EntropyPolynomial
open Real

-- Successive partial tails of the zero-adjusted series.
theorem telescope (k : ℝ) (h : 1 < k) :
    1 / ((k-1)*k) - 1 / (k*(k+1)) = 2 / (k*(k^2-1)) := by
  have hk : 0 < k := by linarith
  have hm : 0 < k-1 := by linarith
  rw [show k^2-1 = (k-1)*(k+1) by ring]
  field_simp
  ring

-- Norm recurrence for the shifted Chebyshev basis.
theorem powers (b : ℕ → ℝ) (b0 : b 0 ≤ 1) (b1 : b 1 ≤ 3)
    (h : ∀ n, b (n+2) ≤ 6*b (n+1) + b n) (n : ℕ) : b n ≤ 7^n := by
  suffices ∀ m : ℕ, b m ≤ 7^m ∧ b (m+1) ≤ 7^(m+1) from (this n).1
  intro m
  induction m with
  | zero => norm_num; exact ⟨b0, by linarith⟩
  | succ m ih =>
    refine ⟨ih.2, (h m).trans ?_⟩
    have a := ih.2
    rw [pow_succ] at a
    rw [pow_succ, pow_succ]
    linarith [ih.1, show (0:ℝ) ≤ 7^m by positivity]

theorem log_scale (u : ℝ) (hu : 1 ≤ u) : log (100*u) ≤ 5*u := by
  have up : 0 < u := by linarith
  have hh : log 100 < 5 := by
    apply (log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 100)).2
    have h : (2.7:ℝ)^5 ≤ (exp 1)^5 :=
      pow_le_pow_left₀ (by norm_num) (by linarith [exp_one_gt_d9]) 5
    rw [← exp_nat_mul] at h
    norm_num at h
    linarith
  rw [log_mul (by norm_num) up.ne']
  linarith [log_le_sub_one_of_pos up]

-- u is the squared scaled cell probability. The pilot supplies exp(-a*u).
theorem rarity (u L a : ℝ) (hu : 1 ≤ u) (hl : 0 ≤ L) (ha : 10*L ≤ a) :
    L * log (100*u) - a*u ≤ -(a*u)/2 := by
  linarith [mul_le_mul_of_nonneg_left (log_scale u hu) hl,
    mul_le_mul_of_nonneg_right ha (show 0 ≤ u by linarith)]

#print axioms telescope
#print axioms powers
#print axioms log_scale
#print axioms rarity
end EntropyPolynomial
