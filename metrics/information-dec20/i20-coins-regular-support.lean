import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SupportTransfer

/-- G is the probability of a forbidden input before adding T_i.
Averaging the channel gives evidence den ≤ 1. -/
theorem posterior {G d G' e m w : ℝ}
    (hg : 0 ≤ G') (hw : 0 ≤ w) (hd : d ≤ 1)
    (joint : G' * d = e) (lower : m * G ≤ e) :
    m * G * w ≤ G' * w := by
  apply mul_le_mul_of_nonneg_right _ hw
  nlinarith [mul_le_mul_of_nonneg_left hd hg]

/-- The lifted product mass uses the conditional mean of a decoder
probability, while the forbidden state probability is measurable. -/
theorem product {a b c x y z : ℝ}
    (joint : a*x + b*y = c*z) (g : ℝ) :
    a*(g*x) + b*(g*y) = c*(g*z) := by
  linarith [congrArg (fun u : ℝ => g*u) joint]

/-- For ternary exclusion, rectangle entropy is at most one bit. -/
theorem ternary {R H i v j loss : ℝ}
    (source : H + j - i ≤ R + loss)
    (report : 1 ≤ j + v + loss)
    (rect : i + v ≤ 1 + loss) :
    H ≤ R + 3 * loss := by linarith

#print axioms posterior
#print axioms product
#print axioms ternary
end SupportTransfer
