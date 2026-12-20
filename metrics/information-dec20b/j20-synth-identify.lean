import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProjectedCounts

/-- The two edge distances on a frustrated square have sum at least two. -/
theorem edgeLoss (a b : ℝ) (h : 2 ≤ a+b) : 2 ≤ a^2 + b^2 := by
  nlinarith [sq_nonneg (a-b), sq_nonneg (a+b-2)]

/-- Remove unmatched slice masses before comparing the residual means. -/
theorem matchRow (p q w a b : ℝ) (hp : w ≤ p) (hq : w ≤ q)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) :
    |(p*a-q*b)-w*(a-b)| ≤ (p-w)+(q-w) := by
  rw [show p*a-q*b-w*(a-b) = (p-w)*a - (q-w)*b by ring]
  have A := mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hp)
  have B := mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr hq)
  have C := abs_sub ((p-w)*a) ((q-w)*b)
  rw [abs_mul, abs_mul (q-w), abs_of_nonneg (sub_nonneg.mpr hp),
    abs_of_nonneg (sub_nonneg.mpr hq)] at C
  linarith

/-- Finite-error substitution after summing Pinsker over the matched slices. -/
theorem tolerance (g B t m e : ℝ) (he : 0 < e)
    (ht : t ≤ e/2) (hm : B*m ≤ e^2/8) (hc : B*t ≤ e^2/8)
    (hg : 4*g^2 ≤ 2*B*(m+2*t)) : g+t ≤ e := by
  have z : g ≤ e/2 := by nlinarith only [he, hm, hc, hg, sq_nonneg (2*g-e), sq_nonneg e]
  linarith only [z, ht]

#print axioms edgeLoss
#print axioms matchRow
#print axioms tolerance
end ProjectedCounts
