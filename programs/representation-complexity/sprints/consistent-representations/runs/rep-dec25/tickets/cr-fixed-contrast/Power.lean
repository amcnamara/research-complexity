import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Fractional

/-- Uniform per-site normalization in the complex polydisk,
    given the triangle bounds on the two norms. -/
theorem ratioBound (u v : ℝ) (hu : u ≤ 1+1/4)
    (hv : 1-1/4 ≤ v) : u/v < 2 := by
  apply (div_lt_iff₀ (show 0 < v by linarith)).mpr
  linarith

/-- Compare one square with its reference, using only the two
    certified products with the same multiplier. -/
theorem relative (a b z e : ℝ) (hz : 0 < z)
    (he : 0 ≤ e) (hs : e ≤ 1/4)
    (hl : 1-e ≤ a*b) (hu : a*b ≤ 1+e)
    (kl : 1-e ≤ z*b^2) (ku : z*b^2 ≤ 1+e) :
    (1-5*e)*z ≤ a^2 ∧ a^2 ≤ (1+5*e)*z := by
  have hb : 0 < b^2 := pos_of_mul_pos_right (show 0 < z*b^2 by linarith) hz.le
  have dl : (1-e)^2 ≤ (a*b)^2 := by nlinarith
  have du : (a*b)^2 ≤ (1+e)^2 := by nlinarith
  constructor
  · by_cases hp : 0 ≤ 1-5*e
    · apply le_of_mul_le_mul_right _ hb
      have aux := mul_le_mul_of_nonneg_left ku hp
      rw [mul_assoc]
      rw [mul_pow] at dl
      nlinarith
    · exact le_trans (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge hp) hz.le)
        (sq_nonneg a)
  · apply le_of_mul_le_mul_right _ hb
    have aux := mul_le_mul_of_nonneg_left kl (show 0 ≤ 1+5*e by linarith)
    rw [mul_assoc]
    rw [mul_pow] at du
    nlinarith [mul_nonneg he (show 0 ≤ 1/4-e by linarith)]

#print axioms ratioBound
#print axioms relative
end Fractional
