import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace BitCheck

/-- Exact sampling-weight cancellation, for positive selector probability. -/
theorem cancel (q x : ℝ) (hq : 0 < q) :
    q * min 1 (x/q) = min q x := by
  rw [mul_min_of_nonneg _ _ hq.le, mul_one, mul_div_cancel₀ _ hq.ne']

/-- The centered term vanishes in expectation given the selected cell. -/
theorem bias (q p x : ℝ) :
    2 * (min q p - min q x) ≤ (p-x) + |x-p| := by
  have h := le_abs_self (x-p)
  have g := neg_le_abs (x-p)
  rcases le_total q p with h₁ | h₁ <;> rcases le_total q x with h₂ | h₂
  · rw [min_eq_left h₁, min_eq_left h₂]; linarith
  · rw [min_eq_left h₁, min_eq_right h₂]; linarith
  · rw [min_eq_right h₁, min_eq_left h₂]; linarith
  · rw [min_eq_right h₁, min_eq_right h₂]; linarith

/-- Each alternative contains a fixed uniform part, even conditional on
a particular protocol history and public tape. -/
theorem floor (a b r : ℝ) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hr : 0 ≤ r) (hr' : r ≤ 1) :
    (1-r)*a*(1-a) ≤ ((1-r)*a+r*b)*(1-((1-r)*a+r*b)) := by
  nlinarith only [mul_nonneg hr (mul_nonneg hb (sub_nonneg.mpr hb')),
    mul_nonneg (mul_nonneg hr (sub_nonneg.mpr hr')) (sq_nonneg (a-b))]

/-- Support on the selected branch persists after dropping one cell. -/
theorem survives (k u : ℕ) (h : 3 ≤ k) (hu : k ≤ 2*u) : 1 ≤ u-1 := by
  omega

#print axioms cancel
#print axioms bias
#print axioms floor
#print axioms survives
end BitCheck
