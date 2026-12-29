import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! The one-field tilt in diameter.md. Use the signed-field comparison
for the three sampled numerator bounds. The other variables are moments
at the same common positive field. -/
namespace MaskTilt

theorem expansion (x y p xy xp yp xyp z : ℝ) :
    (xy + z*xyp)*(1+z*p) - (x+z*xp)*(y+z*yp) =
      (xy-x*y) + (p*xy+xyp-x*yp-y*xp)*z + (p*xyp-xp*yp)*z^2 := by
  ring

theorem cross (x y p xy xp yp xyp : ℝ) :
    p*(p*xy+xyp-x*yp-y*xp) - p^2*(xy-x*y) - (p*xyp-xp*yp) =
      (xp-x*p)*(yp-y*p) := by
  ring

theorem sampled {a b c m s : ℝ} (ha : 0 ≤ a) (hm : |m| ≤ 1)
    (hs : 0 ≤ s) (hs' : s ≤ 1)
    (one : |a + b*(-s) + c*(-s)^2| ≤ a)
    (two : |a + b*(-2*s) + c*(-2*s)^2| ≤ a) :
    (m*b-m^2*a-c)*s^2 ≤ 7*a := by
  rw [abs_le] at one two
  have hc : |c*s^2| ≤ 2*a := by
    rw [abs_le]
    constructor <;> linarith [one.1, one.2, two.1, two.2]
  have hb : |b*s| ≤ 4*a := by
    rw [abs_le] at hc ⊢
    constructor <;> linarith [one.1, one.2, hc.1, hc.2]
  have hmb : m*b*s^2 ≤ 4*a := by
    rw [show m*b*s^2 = m*(b*s)*s by ring]
    apply (le_abs_self _).trans
    rw [abs_mul, abs_mul, abs_of_nonneg hs]
    have h := mul_le_mul hm hb (abs_nonneg _) zero_le_one
    simpa using mul_le_mul h hs' hs (show 0 ≤ 1 * (4*a) by positivity)
  have hn : -c*s^2 ≤ 2*a := by
    rw [neg_mul]
    exact (neg_le_abs _).trans hc
  have hz : 0 ≤ m^2*a*s^2 := by positivity
  linarith

theorem transitive {β a b c m u v : ℝ} (ha : 0 ≤ a) (hm : |m| ≤ 1)
    (hβ : 0 ≤ β) (h1 : β ≤ 1)
    (one : |a+b*(-(β/4))+c*(-(β/4))^2| ≤ a)
    (two : |a+b*(-2*(β/4))+c*(-2*(β/4))^2| ≤ a)
    (coeff : m*b-m^2*a-c = u*v) :
    (β^2*u/128) * (β^2*v/128) ≤ β^2*a/128 := by
  have bound := sampled ha hm (show 0 ≤ β/4 by positivity)
    (show β/4 ≤ 1 by linarith) one two
  rw [coeff] at bound
  have h : β^2 * (u*v) ≤ 128*a := by linarith
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg β)]

#print axioms expansion
#print axioms cross
#print axioms sampled
#print axioms transitive
end MaskTilt
