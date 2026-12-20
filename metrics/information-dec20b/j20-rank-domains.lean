import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedDomains

/-- Squared widths in the orthogonal coordinates. The two child upper
    bounds a,b already include the change of axes factor. -/
theorem width (s a b d e x y : ℝ) (hs : 0 ≤ s) (hd : 0 ≤ d)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (eq : a^2 + b^2 = s^2) (ee : e^2 = x^2+y^2)
    (u : x ≤ a+d) (v : y ≤ b+d) : e ≤ s+2*d := by
  have a1 : a ≤ s := by nlinarith [sq_nonneg b]
  have b1 : b ≤ s := by nlinarith [sq_nonneg a]
  have a2 : x^2 ≤ (a+d)^2 := by nlinarith
  have b2 : y^2 ≤ (b+d)^2 := by nlinarith
  have he : e^2 ≤ (s+2*d)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr a1) hd, mul_nonneg (sub_nonneg.mpr b1) hd]
  nlinarith

/-- Off-diagonal absolute mass must pay for any positive diagonal. -/
theorem column (a b c d : ℝ) (sum : a+b+c+d=0) :
    2*a ≤ |a|+|b|+|c|+|d| := by
  linarith [le_abs_self a, neg_le_abs b, neg_le_abs c, neg_le_abs d]

theorem growth (p q k tr mass : ℝ) (hp : 0 ≤ p) (hk : k ≤ 1/18)
    (ht : 3-9*k ≤ tr) (hm : 2*tr ≤ mass) (hq : mass*p/4 ≤ q) :
    5*p/4 ≤ q := by
  have h : 5 ≤ mass := by linarith
  nlinarith

#print axioms width
#print axioms column
#print axioms growth
end PairedDomains
