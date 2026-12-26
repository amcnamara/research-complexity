import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace RoutedTriples
open Finset

-- A legal small mask supported on selected raw cells.
theorem localPrice {ι : Type*} (s : Finset ι) (w a : ι → ℝ) (cap : ℝ)
    (hw : ∀ i ∈ s, |w i| ≤ cap) (ha : ∀ i ∈ s, |a i| ≤ 1) :
    |∑ i ∈ s, w i*a i| ≤ s.card * cap := by
  apply (abs_sum_le_sum_abs _ s).trans
  calc
    _ ≤ ∑ _i ∈ s, cap := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul]
      exact (mul_le_of_le_one_right (abs_nonneg _) (ha i hi)).trans (hw i hi)
    _ = _ := by simp

-- k = 1/(8R), x = 4η.
theorem contraction (x k : ℝ) (hk : 0 ≤ k) (hk' : k ≤ 1) (hx : x ≤ k/4) :
    Real.exp x * ((1+(1-k)^2)/2) ≤ Real.exp (-k/4) := by
  calc
    _ ≤ Real.exp x * Real.exp (-k/2) := by
      apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
      nlinarith [Real.add_one_le_exp (-k/2)]
    _ ≤ _ := by rw [← Real.exp_add]; exact Real.exp_le_exp.mpr (by linarith)

-- a = 64R. The polynomial factor is absorbed at every t ≥ q.
theorem absorb (a t q : ℝ) (ha : 1 ≤ a) (ht : q ≤ t) :
    8*(t+1)*Real.exp (-2*t/a) ≤ 8*a*Real.exp (-q/a) := by
  have h : 0 < a := by linarith
  have step : t+1 ≤ a*Real.exp (t/a) := by
    have f := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (t/a)) h.le
    rw [mul_add, mul_div_cancel₀ _ h.ne', mul_one] at f
    linarith
  calc
    _ ≤ 8*(a*Real.exp (t/a))*Real.exp (-2*t/a) :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left step (by norm_num))
        (Real.exp_pos _).le
    _ = 8*a*Real.exp (-t/a) := by
      rw [← mul_assoc, mul_assoc (8*a), ← Real.exp_add]
      congr 2
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (Real.exp_le_exp.mpr (div_le_div_of_nonneg_right (neg_le_neg ht) h.le)) (by positivity)

#print axioms localPrice
#print axioms contraction
#print axioms absorb
end RoutedTriples
