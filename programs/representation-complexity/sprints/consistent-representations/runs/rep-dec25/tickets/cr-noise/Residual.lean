import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace NoiseResponse

/-- Keep the preceding displacement loss e unweighted. D is the Young
    parameter, t is the small pin term, and Z is weighted center loss. -/
theorem transfer (D out u q L t e Z : ℝ) (hD : 1 ≤ D) (hZ : 0 ≤ Z)
    (hE : (u-q)^2 ≤ e) (hL : L^2 ≤ 32*Z + 2*t^2)
    (budget : out ≤ 2*e + 8*(2*u + 2*L + t + q)*L + t^2 + q*t) :
    D*out ≤ 2000*(D*e + D^2*Z + D^2*t^2 + q^2) := by
  have d0 : 0 ≤ D := by linarith
  have e0 : 0 ≤ e := le_trans (sq_nonneg _) hE
  have base : out ≤ 10*e + 28*L^2 + 5*t^2 + 24*q*L + q*t := by
    linarith only [budget, hE, sq_nonneg (u-q-L), sq_nonneg (t-L)]
  have y : D*out ≤ 10*D*e + 40*D^2*L^2 + 6*D^2*t^2 + 13*q^2 := by
    have h : 0 ≤ D^2-D := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left base d0, sq_nonneg (q-D*L),
      sq_nonneg (q-D*t), sq_nonneg (D*t), sq_nonneg q,
      mul_nonneg h (sq_nonneg L), mul_nonneg h (sq_nonneg t)]
  linarith only [y, mul_le_mul_of_nonneg_left hL (sq_nonneg D),
    mul_nonneg d0 e0, mul_nonneg (sq_nonneg D) hZ, sq_nonneg (D*t), sq_nonneg q]

/-- The center charge costs at most x after division by its extra weight.
    An untouched center forces the target to vanish, so the small additive
    charge w needs no extra factor for the number of remaining centers. -/
theorem iteration (x y z p w μ : ℝ) (hx : 0 ≤ x) (hm0 : 0 ≤ μ) (hm : μ ≤ 1)
    (hz : z ≤ x) (hp : p ≤ μ*(1+x)) (hw : w ≤ μ)
    (bound : y ≤ 2000*(x + z + p + w)) :
    y ≤ 6000*(x+μ) := by
  linarith [mul_le_mul_of_nonneg_left hm hx]

#print axioms transfer
#print axioms iteration
end NoiseResponse
