import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixInertia

/-- On a nonzero kernel vector, a convexly weighted sum of the two
first-letter masses is strictly positive. The mixed residual is negative. -/
theorem loses (p q a b : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (h : 0 < a + b) :
    0 - (p*a + q*b) < 0 := by
  rcases lt_or_eq_of_le ha with h1|h1
  · linarith [mul_pos hp h1, mul_nonneg hq.le hb]
  · have h2 : 0 < b := by linarith
    linarith [mul_pos hq h2, mul_nonneg hp.le ha]

/-- The two same-state tests on the same image vector sum to a
strictly negative number at a positive-determinant link. -/
theorem intersects (p q x y : ℝ) (h : p < q) (hn : 0 < x+y) :
    (x-(1-p)*(x+y)) + (y-q*(x+y)) < 0 := by
  nlinarith [mul_pos (sub_pos.mpr h) hn]

/-- Two small negative indices at each of two consecutive cuts
imply the two-step growth inequality. -/
theorem growth (r s t a b c d : ℝ)
    (hs : s ≤ 2*r) (h : 2*r - a - b - c - d ≤ t)
    (ha : 16*a ≤ r) (hb : 16*b ≤ r) (hc : 16*c ≤ s) (hd : 16*d ≤ s) :
    13*r ≤ 8*t := by linarith

theorem cube (r t : ℝ) (hr : 0 < r) (h : 13*r ≤ 8*t) :
    4*r^3 ≤ t^3 := by
  have ht : 0 ≤ t := by linarith
  have h1 : (13*r)^3 ≤ (8*t)^3 := pow_le_pow_left₀ (by linarith) h 3
  have h2 : 0 < r^3 := pow_pos hr 3
  linarith

/-- The log telescoping bound, with at most two affected steps per cut. -/
theorem charge (n h b m l : ℝ) (hb : b ≤ 2*h)
    (lower : 2*(n-2-b) - 6*b ≤ 3*l) (upper : l ≤ 2*m + 2) :
    n ≤ 8*h + 3*m + 5 := by linarith

#print axioms loses
#print axioms intersects
#print axioms growth
#print axioms cube
#print axioms charge
end SuffixInertia
