import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar part of five.md. Parameters have been divided by the total mass
outside the two positive cells. The geometry and the resulting moment
constraints are hypotheses. -/
namespace FiveInAFlat

theorem dispersed {x y h z r L V B : ℝ}
    (hz : 0 ≤ z) (hl : 1 ≤ L) (hh : h ≤ (4+z)/9)
    (ex : (1+4*z)/3 ≤ x+y)
    (variance : V ≤ (1-2*x)*(1-2*y)) (b : B ≤ z^2)
    (pair : x*y ≤ r) (rpos : 0 ≤ x*y) (rh : r ≤ h*z)
    (diagonal : 3*(x^2+y^2) ≤ L*(V+2*r+4*B)) :
    3*(x+y)^2 ≤ 3*L*((1+4*z)/3)^2 := by
  have a : V+2*r+4*B+6*x*y ≤ 3*((1+4*z)/3)^2 := by
    linarith only [variance, b, pair, rh, ex, mul_le_mul_of_nonneg_right hh hz]
  have pos : 0 ≤ L := by linarith
  linarith only [diagonal, mul_le_mul_of_nonneg_left a pos,
    mul_le_mul_of_nonneg_right hl rpos]

theorem secondMoment {x y h z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hxy : y ≤ x)
    (hs : 2*x^2 ≤ (1-h-z)*(1-(x+y)-h+z)+2*z^2) :
    (x+y)^2/2 ≤ (1-h-z)*(1-(x+y)-h+z)+2*z^2 := by
  nlinarith only [hs, mul_nonneg (sub_nonneg.mpr hxy) (show 0 ≤ 3*x+y by linarith)]

theorem omitHeavy {s h z u : ℝ}
    (h1 : 0 ≤ 1-h-z) (h2 : 0 ≤ 1-s-h+z)
    (hz : 0 ≤ z) (hu : u ≤ h) (ex : (1+4*z)/3 ≤ s)
    (hs : s^2/2 ≤ (1-h-z)*(1-s-h+z)+2*z^2) :
    0 ≤ (1-u-z)*(1-(1+4*z)/3-u+z)+2*z^2-(1+4*z)^2/18 := by
  have q : 0 ≤ (1+4*z)/3 := by linarith
  have cmp := mul_le_mul (show 1-h-z ≤ 1-u-z by linarith)
    (show 1-s-h+z ≤ 1-(1+4*z)/3-u+z by linarith) h2
    (show 0 ≤ 1-u-z by linarith)
  nlinarith only [hs, cmp, ex, q]

theorem heavyImpossible {x y h z : ℝ}
    (hz : 0 ≤ z) (hz' : z < 1/2) (hh : (4+z)/9 ≤ h)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hxy : y ≤ x)
    (ex : (1+4*z)/3 ≤ x+y)
    (h1 : 0 ≤ 1-h-z) (h2 : 0 ≤ 1-(x+y)-h+z)
    (omitBound : 2*x ≤ 1-h+z)
    (hs : 2*x^2 ≤ (1-h-z)*(1-(x+y)-h+z)+2*z^2)
    (pair : x*y ≤ h*z) : False := by
  have bound := secondMoment hx hy hxy hs
  have small : z < 9/100 := by
    by_contra! big
    have nonneg := omitHeavy h1 h2 hz hh ex bound
    have neg := mul_neg_of_pos_of_neg (show 0 < 1-2*z by linarith)
      (show 11-130*z < 0 by linarith)
    linarith only [nonneg, neg]
  have htop : h < 11/20 := by
    by_contra! high
    have nonneg := omitHeavy h1 h2 hz high ex bound
    nlinarith only [nonneg, hz, mul_le_mul_of_nonneg_right small.le hz]
  let t := (1-h+z)/2
  have xt : x ≤ t := by dsimp [t]; linarith only [omitBound]
  have mono : t*((1+4*z)/3-t) ≤ h*z := by
    nlinarith only [pair, mul_le_mul_of_nonneg_left ex (show 0 ≤ t by linarith),
      mul_nonneg (sub_nonneg.mpr xt) (show 0 ≤ t-y by linarith)]
  dsimp [t] at mono
  have base : 4/9 ≤ h := by linarith
  have slope : 0 < 14*h-4-5*(9/100+z) := by linarith
  have up := mul_pos (sub_pos.mpr small) slope
  have convex := mul_nonneg (sub_nonneg.mpr base) (sub_nonneg.mpr htop.le)
  linarith only [up, convex, htop, mono]

#print axioms dispersed
#print axioms secondMoment
#print axioms omitHeavy
#print axioms heavyImpossible

end FiveInAFlat
