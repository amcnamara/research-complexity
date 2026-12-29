import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.NormNum

namespace DegreeVolume

/-- Integer version of the exponential-to-quadratic discount. -/
theorem discount (d : Nat) (lo : 1 ≤ d) (hi : d ≤ 30) :
    2^d * 30^2 ≤ 2^30 * d^2 := by
  interval_cases d <;> decide

/-- With L the number of available groups and T their total
normalized dimension, the ordered-tuple majorant is monotone up to L. -/
theorem slope (T U L : ℚ) (lo : 0 ≤ T) (hu : T ≤ U) (hl : U ≤ L) :
    8*T^7*L - 7*T^8 ≤ 8*U^7*L - 7*U^8 := by
  have h : 0 ≤ U - T := sub_nonneg.mpr hu
  have k : 0 ≤ L - U := sub_nonneg.mpr hl
  let x := U - T
  let y := L - U
  have hx : 0 ≤ x := h
  have hy : 0 ≤ y := k
  have eq : 8*U^7*L - 7*U^8 - (8*T^7*L - 7*T^8) =
      8*y*(U^7 - T^7) +
      (28*T^6*x^2 + 56*T^5*x^3 + 70*T^4*x^4 +
       56*T^3*x^5 + 28*T^2*x^6 + 8*T*x^7 + x^8) := by
    dsimp [x, y]
    ring
  have hdiff : 0 ≤ U^7 - T^7 := sub_nonneg.mpr (pow_le_pow_left₀ lo hu 7)
  apply sub_nonneg.mp
  rw [eq]
  exact add_nonneg (mul_nonneg (by positivity) hdiff) (by positivity)

/-- The factor C(30) pays for every terminal index. -/
theorem price :
    let r : ℚ := 1091 * 13500 / (10^6 * 30)
    let c : ℚ := 241 * 2^121 * (6*241^2+12+32*243*((121*122:ℚ)/4+1))
    c * (8*r^7 - 7*r^8) / (40320 * (16*13500)^8) +
      (2:ℚ)^80 / (16*13000)^8 < 31 / 10000 := by
  norm_num

end DegreeVolume
#print axioms DegreeVolume.discount
#print axioms DegreeVolume.slope
#print axioms DegreeVolume.price
