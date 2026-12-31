import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace UdisjExtract
open Finset

variable {I Ω : Type} [Fintype I] [Fintype Ω]

/-- One column works for both the Schur complement and the inverse trace.
    The first array is the sum of the diagonal loss and the first quadratic form. -/
theorem barrierPick (m T : ℝ) (x d : I → ℝ) (hm : 0 < m) (hT : 0 ≤ T)
    (size : (Fintype.card I : ℝ) = 1024*m)
    (nx : ∀ i, 0 ≤ x i) (nd : ∀ i, 0 ≤ d i)
    (mass : ∑ i, x i ≤ (1024*m)/16 + 20*m)
    (second : ∑ i, d i ≤ 32*m + 8*m*T) :
    ∃ i, x i < 1/4 ∧ 4*d i ≤ 4+T := by
  have pos : 0 < 4 + T := by positivity
  by_contra missing
  have bad (i : I) : 4 + T ≤ 4 * (4 + T) * x i + 4 * d i := by
    by_cases small : x i < 1/4
    · have large : ¬4*d i ≤ 4+T := fun h => missing ⟨i, small, h⟩
      linarith only [large, mul_nonneg pos.le (nx i)]
    · linarith only [mul_le_mul_of_nonneg_left (le_of_not_gt small) pos.le, nd i]
  have h := sum_le_sum (s := univ) (fun i _ => bad i)
  rw [sum_const, card_univ, nsmul_eq_mul, size, sum_add_distrib, ← mul_sum, ← mul_sum] at h
  linarith only [h, second, mul_le_mul_of_nonneg_left mass pos.le, mul_pos hm pos]

/-- Given the Schur complement and trace formulas, propagate the barrier. -/
theorem barrierStep (j T S d φ : ℝ) (t : 0 ≤ T)
    (schur : 1/4 ≤ S) (chosen : 4*d ≤ 4+T) (old : φ + T ≤ 8*j) :
    φ + (1+d)/S ≤ 8*(j+1) := by
  have pos : 0 < S := by linarith
  have inc : (1+d)/S ≤ 8+T := by
    apply (div_le_iff₀ pos).mpr
    linarith only [chosen, mul_le_mul_of_nonneg_left schur (show 0 ≤ 8+T by positivity)]
  linarith

/-- The two moment estimates on the maxima have already been summed over rows.
    The orientation is fixed before any vector of errors is specified. -/
theorem commonOrientation [Nonempty Ω] (m : ℝ) (hm : 0 < m) (M : Ω → I → ℝ)
    (moment : m * ∑ w, ∑ i, (M w i)^2 ≤ (Fintype.card Ω : ℝ) * (72 / 2^24)) :
    ∃ w, ∀ e : I → ℝ, (∀ i, |e i| ≤ 2 * M w i) → 4096*m * ∑ i, (e i)^2 ≤ 1 := by
  have good : ∃ w, m * ∑ i, (M w i)^2 ≤ 72 / 2^24 := by
    by_contra! bad
    have h := sum_lt_sum_of_nonempty univ_nonempty (fun i _ => bad i)
    rw [sum_const, card_univ, nsmul_eq_mul, ← mul_sum] at h
    exact (not_lt_of_ge moment) h
  obtain ⟨w, bound⟩ := good
  refine ⟨w, fun e h => ?_⟩
  have hs (i : I) : (e i)^2 ≤ 4 * (M w i)^2 := by
    have hx := abs_le.mp (h i)
    nlinarith only [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hx.1)]
  have ht := sum_le_sum (s := univ) (fun i _ => hs i)
  rw [← mul_sum] at ht
  linarith only [bound, mul_le_mul_of_nonneg_left ht hm.le]

/-- In (27) the inputs are scaled by sqrt(m). The shift is bounded by 2*d. -/
theorem orientedLoss (d err pair : ℝ)
    (diam : err ≤ 1/2) (range : pair ≤ 1/64)
    (recovery : 2*(1-1/512)*d ≤ err + 4*pair) :
    2*d ≤ 1 ∧ (err = 0 → 2*d ≤ 1/8) := by
  constructor
  · linarith
  · intro h
    linarith

#print axioms barrierPick
#print axioms barrierStep
#print axioms commonOrientation
#print axioms orientedLoss
end UdisjExtract
