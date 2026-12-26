import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TriangleVote

/-- For the prefix votes a corrected negative draw is constant
    and any remaining positive vote is ordered by the prefix length. -/
theorem ordered (r w d i : ℕ) (h : r + d ≤ w) (yes : i < r + d) :
    i < w := yes.trans_le h

/-- A constant submixture would have the same means on two permutation
    orbits. The second yes graph loses only one triangle-covered edge. -/
theorem noCancellation (aYes aNo c b r : ℝ)
    (positive : aNo ≤ aYes) (mass : 0 < b)
    (yes : c = aYes + b * (r + 1)) (no : c = aNo + b * r) : False := by
  linarith

/-- A one-edge jump in the guard load cannot be flattened on a band
    by adding any increasing function. -/
theorem jump (gLo gHi aLo aHi r : ℝ)
    (large : gLo + r ≤ gHi) (mono : aLo ≤ aHi) :
    r ≤ (gHi + aHi) - (gLo + aLo) := by
  linarith

#print axioms ordered
#print axioms noCancellation
#print axioms jump

end TriangleVote
