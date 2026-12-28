import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RowCharge

-- All incidence counts here are for retained small rows across the family.
theorem trim (N I d M q : ℚ) (n : 0 < N) (mi : 0 ≤ M)
    (exposure : N/8*d ≤ I) (total : I ≤ M*N*q^2/64) :
    d ≤ M*q^2 := by
  apply le_of_mul_le_mul_left _ n
  linarith [mul_nonneg (mul_nonneg mi n.le) (sq_nonneg q)]

-- The derivative estimate supplied by the product-measure calculation.
theorem slope (P d t : ℚ) (hp : 1/8 ≤ P)
    (cs : 4*P*d^2 ≤ t) : d^2 ≤ 2*t := by
  linarith [mul_nonneg (sub_nonneg.mpr hp) (sq_nonneg d)]

theorem small (jump scale q δ : ℚ) (h : 0 < q)
    (width : scale ≤ δ*q/8) (bound : 7*q*jump ≤ 16*scale) :
    jump ≤ 2*δ/7 := by
  apply le_of_mul_le_mul_left _ h
  linarith

theorem large (δ small erased large : ℚ)
    (erase : erased ≤ δ/4) (upper : small ≤ 2*δ/7+δ/21)
    (sep : δ ≤ small + erased + large) : 5*δ/12 ≤ large := by linarith

theorem intervals (δ q mass : ℚ) (hd : 0 ≤ δ) (hq : 0 ≤ q)
    (expectation : (7*q/16)*(3/4)*(5*δ/12) ≤ mass) :
    δ*q/8 ≤ mass := by linarith [mul_nonneg hd hq]

#print axioms trim
#print axioms slope
#print axioms small
#print axioms large
#print axioms intervals
end RowCharge
