import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps of thin_padding.md. Probability laws, Bessel's inequality,
the choice bound and the reduction to a random row are hand arguments. -/
namespace ThinPadding

-- Conditional covariance with a Bernoulli coordinate before normalization.
theorem centered (r a b : ℝ) :
    r * (1-r) * a + (1-r) * (0-r) * b = r * (1-r) * (a-b) := by
  ring

-- Four cells for the two independent bits. Only the double miss is used.
theorem omitted (r x y : ℝ) :
    (1-r)*(1-r)*(x*y) + (1-r)*r*0 + r*(1-r)*0 + r*r*0 =
      (1-r)^2 * (x*y) := by
  ring

theorem tail (l : ℝ) (hl : 256 ≤ l) :
    11/8 + l/65536 - l/128 ≤ -(1/2) := by
  linarith

theorem badQuestions (b : ℝ) (hb : b ≤ 1/16) :
    (1-b)/3 - b ≥ 1/4 := by
  linarith

theorem small (x y : ℝ) (hx : x^2 ≤ 2/65536)
    (hy : y^2 ≤ 2*256/65536) : x + y < 1/4 := by
  nlinarith [sq_nonneg (x-y)]

theorem large (x y z e : ℝ) (hx : x^2 ≤ 2/65536)
    (hy : y ≤ 1/64) (hz : z ≤ 1/64) (he : e ≤ 1/64) :
    x + 3/32 + y + z + e < 1/4 := by
  nlinarith [sq_nonneg (x - 1/64)]

#print axioms centered
#print axioms omitted
#print axioms tail
#print axioms badQuestions
#print axioms small
#print axioms large
end ThinPadding
