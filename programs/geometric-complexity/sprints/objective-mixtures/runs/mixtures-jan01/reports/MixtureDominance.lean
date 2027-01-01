import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MixtureDominance

/-- A partial bank mask contributes at least one compensating unit. -/
theorem bank (s r : ℝ) (hs : 1 ≤ s) (hr : s ≤ r - 1) :
    r - 1 ≤ s * (r - s) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ r - 1 - s by linarith)]

/-- The wrong count of low labels is separated by one full gap. -/
theorem count (z gap d : ℝ) (hg : z/4 ≤ gap) (hd : d < z/4)
    (b : ℝ) (h : 1 ≤ b) (hcost : b * gap ≤ d) (hz : 0 ≤ z) : False := by
  have h0 : 0 ≤ gap := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) h0]

/-- On the correct count the word inequality pays for the separation. -/
theorem penalty (r z x p e f l : ℝ) (hr : 1 ≤ r)
    (he : 0 ≤ e) (hf : 0 ≤ f) (hl : 0 ≤ l)
    (hx : 4*z/3 - e ≤ x)
    (hp : p ≤ f + 4*(r-1)*e)
    (hword : 0 ≤ z - x + p + l) :
    z ≤ 16*r*(e+f+l) := by
  have h : z ≤ 3*l + 3*f + (12*r-9)*e := by linarith
  nlinarith [mul_nonneg (show 0 ≤ 4*r+9 by linarith) he,
    mul_nonneg (show 0 ≤ 16*r-3 by linarith) hf,
    mul_nonneg (show 0 ≤ 16*r-3 by linarith) hl]

/-- The two hit layers certify a strict deficit even after bounded error. -/
theorem gap (a b a' b' : ℝ) (hy : (4*b-a)/3 ≤ -1)
    (ha : a - 1/8 ≤ a') (hb : b' ≤ b + 1/8) (hn : 0 ≤ b') :
    2 ≤ a' ∧ b' ≤ a'/4 := by
  constructor <;> linarith

theorem cap (d m mu x e : ℝ) (hd : 1 ≤ d)
    (hm : 2 ≤ m) (hmu : mu ≤ m + 1/4)
    (hx : x ≤ d * mu) (he : e ≤ x) : e ≤ 2*d*m := by
  have h : mu ≤ 2*m := by linarith
  nlinarith [mul_nonneg (show 0 ≤ d by linarith) (sub_nonneg.mpr h)]

/-- If a product is nonnegative and its square is capped by a multiple
    of itself, division is unnecessary even when the product is zero. -/
theorem leverage (x c : ℝ) (hc : 0 ≤ c) (hb : x^2 ≤ c*x) :
    x ≤ c := by
  by_contra! h
  nlinarith [mul_pos (show 0 < x by linarith) (sub_pos.mpr h)]

/-- Separating one hinge into two maxima. -/
theorem hinge (a b : ℝ) : max (a-b) 0 = max a b - b := by
  rcases le_total a b with h | h
  · rw [max_eq_right (sub_nonpos.mpr h), max_eq_right h, sub_self]
  · rw [max_eq_left (sub_nonneg.mpr h), max_eq_left h]

theorem share (a b p q : ℝ) : (a + b) - (p + q) = (a-p) + (b-q) := by
  ring

#print axioms bank
#print axioms count
#print axioms penalty
#print axioms gap
#print axioms cap
#print axioms leverage
#print axioms hinge
#print axioms share
end MixtureDominance
