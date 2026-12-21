import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
namespace MedianFeedback

-- A validation report within delta distinguishes large from small exits.
theorem split (a estimate d : ℝ) (h : |estimate - a| ≤ d) :
    (estimate ≤ 2*d → a ≤ 3*d) ∧ (2*d < estimate → d < a) := by
  rw [abs_le] at h
  constructor <;> intro <;> linarith

-- Unbiased sampling and exact centered second moment for one contribution.
theorem thinning (a q : ℝ) (hq : 0 < q) :
    q*(a/q - a) + (1-q)*(-a) = 0 ∧
    q*(a/q - a)^2 + (1-q)*(-a)^2 = (1-q)*a^2/q := by
  constructor <;> field_simp <;> ring

-- Only mass in mutually exclusive stopping nodes enters the sum.
theorem variance {ι : Type*} (s : Finset ι) (a : ι → ℝ) (d q : ℝ)
    (hd : 0 ≤ d) (hq : 0 < q)
    (mass : ∑ i ∈ s, a i ≤ 1)
    (ha : ∀ i ∈ s, 0 ≤ a i ∧ a i ≤ 3*d) :
    ∑ i ∈ s, (1-q)*(a i)^2/q ≤ 3*d/q := by
  simp only [div_eq_mul_inv, ← sum_mul]
  apply mul_le_mul_of_nonneg_right _ (inv_nonneg.mpr hq.le)
  calc
    _ ≤ ∑ i ∈ s, 3*d*a i := by
      apply sum_le_sum
      intro i hi
      obtain ⟨h0,h1⟩ := ha i hi
      nlinarith [mul_nonneg hq.le (sq_nonneg (a i)), mul_le_mul_of_nonneg_right h1 h0]
    _ ≤ 3*d := by
      rw [← mul_sum]
      nlinarith

-- The predecessor and selected cut can both depend on the whole record.
theorem crossing (before after estBefore estAfter : ℝ)
    (hb : |estBefore-before| ≤ 1/20) (ha : |estAfter-after| ≤ 1/20)
    (lo : estBefore < 1/2) (hi : 1/2 ≤ estAfter) :
    before ≤ 55/100 ∧ 45/100 ≤ after := by
  rw [abs_le] at hb ha
  constructor <;> linarith

#print axioms split
#print axioms thinning
#print axioms variance
#print axioms crossing
end MedianFeedback
