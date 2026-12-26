import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two-positive-pair combination and the exact cost of clipping in pairs.md. -/
namespace TwoPairs

theorem combine {x y m b : ℝ}
    (hx : x ≤ b) (hy : y ≤ b) (hq : x+y ≤ m+b) :
    3*(x+y) ≤ m+5*b := by linarith

theorem pay {a u b L s d : ℝ}
    (ha : 0 ≤ a) (hu : 0 ≤ u) (hb : 0 ≤ b)
    (hs : a+u+b = 1)
    (hc : d ≤ u/4 + 3*u^2/4)
    (hp : 3*a^2 ≤ 2*(a+u)*b + 5*b^2 + 5*d + 8*L*s) :
    a-5/8 ≤ L*s := by
  have eq : 3*a^2 - 2*(a+u)*b - 5*b^2 - 5*(u/4+3*u^2/4)
      = 8*a-5+u*(27*b+3*a)/4 := by
    rw [show b = 1-a-u by linarith only [hs]]
    ring
  linarith only [eq, hp, hc, mul_nonneg hu ha, mul_nonneg hu hb]

theorem close {s L : ℝ} (hs : s ≤ 1/8+(7/8)*(3/8))
    (hl : 0 ≤ L) (h : L ≤ L*s) : L = 0 := by
  linarith only [hl, h, mul_le_mul_of_nonneg_left hs hl]

#print axioms combine
#print axioms pay
#print axioms close

end TwoPairs
