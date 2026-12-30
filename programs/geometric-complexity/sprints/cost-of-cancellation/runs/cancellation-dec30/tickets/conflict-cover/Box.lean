import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConflictBox

/-- At legal sign words the offset is already valid. Off the affine
subspace, a quarter of the redundant checks pay the whole missing cap. -/
theorem column (cap raw m beta : ℝ) (hm : 0 ≤ m)
    (h : raw ≤ cap + m)
    (cases : (beta = 0 ∧ raw ≤ cap) ∨ 1/4 ≤ beta) :
    0 ≤ cap - raw + 4*m*beta := by
  rcases cases with eq | large
  · rw [eq.1]
    linarith [eq.2]
  · linarith [mul_le_mul_of_nonneg_left large hm]

/-- The affordable three factors: a column, the lifted Hamming comparison,
and a sum of local nonnegative corrections. -/
theorem split (cap raw tested m beta d : ℝ) (hm : 0 ≤ m) (hd : beta ≤ d)
    (h : tested - raw ≤ 2*d)
    :
    0 ≤ 4*m*(d-beta) ∧ 0 ≤ 2*d + raw - tested ∧
    cap - raw + 4*m*beta + 4*m*(d-beta) + (2*d + raw - tested) =
      cap - tested + 2*(1+2*m)*d := by
  exact ⟨mul_nonneg (by linarith) (sub_nonneg.mpr hd), by linarith, by ring⟩

#print axioms column
#print axioms split

end ConflictBox
