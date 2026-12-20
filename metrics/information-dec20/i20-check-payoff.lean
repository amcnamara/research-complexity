import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PayoffReview

/-- Marginal TV losses at one joint prefix from two directed errors.
The squared error survives averaging to each separate prefix. -/
theorem localLoss (a b r s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h₁ : a ≤ r+b/3) (h₂ : b ≤ s+a/3) :
    a^2 + b^2 ≤ 9/2*(r^2+s^2) := by
  have h : a+b ≤ 3/2*(r+s) := by linarith
  have hp : 0 ≤ 3/2*(r+s)+(a+b) := by linarith
  linarith only [mul_nonneg hp (sub_nonneg.mpr h), mul_nonneg ha hb,
    sq_nonneg (r-s)]

/-- A maximal correction after the product step. Given the report,
the edit probability c is at most 18 times the marginal mismatch d. -/
theorem corrected (c d cost : ℝ) (hc : 0 ≤ c) (h : c ≤ 18*d)
    (bound : cost ≤ 72*c^2) : cost ≤ 1296*d*c := by
  linarith only [bound, mul_nonneg hc (sub_nonneg.mpr h)]

/-- KL budget after the sequential correction and a second score tilt. -/
theorem incompatible (t e b r gap : ℝ) (ht : t ≤ 1/(2:ℝ)^64)
    (he : e ≤ 1/(2:ℝ)^30) (hb : b ≤ t + 11664*(e+t))
    (hr : r^2 ≤ b) (hg : 1/144 ≤ gap)
    (forced : gap ≤ 1/(2:ℝ)^32 + t + b + r) : False := by
  have small : b < (1/256:ℝ)^2 := by linarith
  have hs : r < 1/256 := by
    by_contra! h
    linarith only [hr, small, mul_nonneg (sub_nonneg.mpr h)
      (show 0 ≤ r + 1/256 by linarith)]
  linarith

#print axioms localLoss
#print axioms corrected
#print axioms incompatible
end PayoffReview
