import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PosteriorPivot

/-- Channel error probabilities with a fixed tape bit. -/
theorem rate (e : ℝ) :
    ((0 + e/2) + (3/4-e/2))/2 = (3:ℝ)/8 ∧
    ((0 + e/2) + (1-(3/4-e/2)))/2 = (1:ℝ)/8 + e/2 :=
  ⟨by ring, by ring⟩

/-- Wire and sum check, in bits. m is the number of nonpivot sites. -/
theorem excess (m c a b h : ℝ) (hw : (m+1) - 1/2 ≤ a)
    (hh : h ≤ 1 + (m+1)*b - m*c/8) :
    (m+1) + m*c/8 - 3/2 ≤ a + (m+1)*b - h := by
  linarith

/-- The claimed strict entropy gap reduces to integer inequalities. -/
theorem gap : 4*3^3*5^5 < 7^7 ∧ 128 < 2^8 := by decide

#print axioms rate
#print axioms excess
#print axioms gap
end PosteriorPivot
