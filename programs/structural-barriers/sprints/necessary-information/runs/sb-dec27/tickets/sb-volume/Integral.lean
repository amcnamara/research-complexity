import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VolumeIntegral

/-- The two available coefficients give the required total using
nonnegative decrements. Row two has enough slack for the carry. -/
theorem fit {n a R r : ℤ} (hn : 0 ≤ n) (ha : 0 ≤ a) (hr : r ≤ R) :
    ∃ d e : ℤ, 0 ≤ d ∧ 0 ≤ e ∧ e ≤ a ∧
      R - (a+1)*d - e = r ∧ n*e ≤ n*a := by
  have h : 0 < a+1 := by omega
  refine ⟨(R-r) / (a+1), (R-r) % (a+1), ?_, ?_, ?_, ?_, ?_⟩
  · exact Int.ediv_nonneg (by omega) (by omega)
  · exact Int.emod_nonneg _ h.ne'
  · have := Int.emod_lt_of_pos (R-r) h
    omega
  · linarith only [Int.emod_add_ediv (R-r) (a+1)]
  · apply mul_le_mul_of_nonneg_left _ hn
    have := Int.emod_lt_of_pos (R-r) h
    omega

/-- For a single group sign, the price is the excess in side width. -/
theorem price {r c excess : ℤ} (h : excess ≤ c) :
    4*r - (r-excess) ≤ 3*r+c := by omega

#print axioms fit
#print axioms price
end VolumeIntegral
