import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-!
Charge a collection of scores selected by a full transcript. No stopping
time or independence of the selected scores is assumed. One cell pair
at a time, X is its hidden assignment, Y the full transcript, and I the
pool occurrences (with an extra null occurrence for unused charge).
-/
namespace Selection
open Finset Real

-- Same log tangent as cr-late/Hidden.lean. Here p is a posterior mass.
private theorem tangent (p q s : ℝ) (hp : 0 ≤ p) (hq : 0 < q) :
    p * s ≤ p * log (p / q) + q * exp s - p := by
  rcases hp.eq_or_lt with h | h
  · simpa [← h] using (mul_pos hq (exp_pos s)).le
  have e := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (div_pos (mul_pos hq (exp_pos s)) h)) h.le
  rw [log_div (mul_pos hq (exp_pos s)).ne' h.ne',
      log_mul hq.ne' (exp_pos _).ne', log_exp, mul_sub, mul_sub,
      mul_div_cancel₀ _ h.ne', mul_one] at e
  rw [log_div h.ne' hq.ne']
  linarith

variable {X I Y : Type*} [Fintype X] [Fintype I] [Fintype Y]

theorem posterior (p q f : X → ℝ) (L : ℝ) (hp : ∀ x, 0 ≤ p x)
    (hq : ∀ x, 0 < q x) (mp : ∑ x, p x = 1)
    (mgf : ∑ x, q x * exp (f x - L) ≤ 1) :
    ∑ x, p x * f x ≤ L + ∑ x, p x * log (p x / q x) := by
  have h := sum_le_sum (s := univ) fun x _ =>
    tangent (p x) (q x) (f x - L) (hp x) (hq x)
  simp only [mul_sub, sum_sub_distrib, sum_add_distrib, ← sum_mul, mp] at h
  linarith

/-- With m the observed transcript law, p its posteriors and q the prior,
the second term inside the final parentheses is the mutual information.
The mgf hypothesis is under q even for the adaptively selected tests. -/
theorem transcript (m : Y → ℝ) (p : Y → X → ℝ) (q : X → ℝ)
    (cost : Y → I → ℝ) (score : Y → I → X → ℝ) (R L : ℝ)
    (hm : ∀ y, 0 ≤ m y) (mm : ∑ y, m y = 1)
    (hp : ∀ y x, 0 ≤ p y x) (mp : ∀ y, ∑ x, p y x = 1)
    (hq : ∀ x, 0 < q x)
    (hc : ∀ y i, 0 ≤ cost y i) (budget : ∀ y, ∑ i, cost y i = R)
    (mgf : ∀ y i, ∑ x, q x * exp (score y i x - L) ≤ 1) :
    (∑ y, m y * ∑ i, cost y i * ∑ x, p y x * score y i x) ≤
      R * (L + ∑ y, m y * ∑ x, p y x * log (p y x / q x)) := by
  let D (y : Y) := ∑ x, p y x * log (p y x / q x)
  have per (y : Y) :
      (∑ i, cost y i * ∑ x, p y x * score y i x) ≤ R * (L + D y) := by
    rw [← budget y, sum_mul]
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      (posterior _ _ _ _ (hp y) hq (mp y) (mgf y i)) (hc y i)
  calc
    _ ≤ ∑ y, m y * (R * (L + D y)) :=
      sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (per y) (hm y)
    _ = R * ∑ y, m y * (L + D y) := by
      rw [mul_sum]
      exact sum_congr rfl fun y _ => mul_left_comm _ _ _
    _ = _ := by
      simp only [mul_add, sum_add_distrib, ← sum_mul, mm, one_mul, D]

#print axioms posterior
#print axioms transcript
end Selection
