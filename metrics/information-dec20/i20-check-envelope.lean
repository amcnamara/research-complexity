import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace EnvelopeReview

/-- Per-turn charge, normalized by a common smoothness constant.
a = motion, b = wrong-direction distance, y = square root of b.
Choose h freely, then c,d large enough. No depth term. -/
theorem turn (a b y t h c d r : ℝ)
    (ht : 0 < t) (hh : 0 < h) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (cBudget : 1 ≤ 4*h*c) (dBudget : 1 ≤ d*(h*t^2)^3)
    (root : y^2 = b)
    (small : a ≤ t → r ≤ a*b) (big : t < a → r ≤ y) :
    r ≤ h*a^2+(c+d)*b^2 := by
  rcases le_or_gt a t with ha | ha
  · have main : a*b ≤ h*a^2+c*b^2 := by
      apply le_of_mul_le_mul_left _ (show 0 < 4*h by positivity)
      linarith only [sq_nonneg (2*h*a-b),
        mul_le_mul_of_nonneg_right cBudget (sq_nonneg b)]
    linarith only [small ha, main, mul_nonneg hd (sq_nonneg b)]
  have bound : h*t^2 ≤ h*a^2 := mul_le_mul_of_nonneg_left
    (by nlinarith) hh.le
  rcases le_or_gt y (h*t^2) with hy | hy
  · linarith only [big ha, bound, hy, mul_nonneg (add_nonneg hc hd) (sq_nonneg b)]
  have pow : (h*t^2)^3 ≤ y^3 := pow_le_pow_left₀ (by positivity) hy.le 3
  have step := dBudget.trans (mul_le_mul_of_nonneg_left pow hd)
  have endp := mul_le_mul_of_nonneg_right step (show 0 ≤ y by
    exact le_trans (by positivity) hy.le)
  rw [← root]
  linarith only [endp, big ha, mul_nonneg hh.le (sq_nonneg a),
    mul_nonneg hc (sq_nonneg (y^2))]

#print axioms turn
end EnvelopeReview
