import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OnePath

-- G m is the sum of the first m positive-lag covariances.
theorem cov_sum (A : ℝ) (G : ℕ → ℝ) (base : G 0 = 0)
    (step : ∀ i : ℕ, G (i+1) ≤ G i + A * (3/4 : ℝ)^i) (m : ℕ) :
    G m ≤ 4 * A * (1 - (3/4 : ℝ)^m) := by
  induction m with
  | zero => simp [base]
  | succ m ih =>
    rw [pow_succ]
    linarith [step m]

-- V m is the variance of a count in m consecutive disjoint blocks.
theorem count_var (A : ℝ) (hA : 0 ≤ A) (G V : ℕ → ℝ)
    (base : G 0 = 0) (step : ∀ i : ℕ, G (i+1) ≤ G i + A * (3/4 : ℝ)^i)
    (empty : V 0 = 0) (add : ∀ i : ℕ, V (i+1) ≤ V i + 1/4 + 2 * G i)
    (m : ℕ) : V m ≤ (m : ℝ) * (1/4 + 8*A) := by
  induction m with
  | zero => simp [empty]
  | succ m ih =>
    rw [Nat.cast_succ]
    have hp := mul_nonneg hA (pow_nonneg (show (0:ℝ) ≤ 3/4 by norm_num) m)
    linarith [cov_sum A G base step m, add m]

theorem testing (p q : ℝ) (hp : 2/3 ≤ p) (hq : q ≤ 1/3)
    (htv : p - q ≤ 1/4 + 1/24) : False := by
  linarith

#print axioms cov_sum
#print axioms count_var
#print axioms testing
end OnePath
