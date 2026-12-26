import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace NeutralDecoder

/-- The number of other true entries at the known count certifies a zero. -/
theorem exclusion (elsewhere b total : ℕ) (h : elsewhere+b = total) :
    total ≤ elsewhere ↔ b = 0 := by omega

/-- For a present entry both prefix and suffix lower cuts force its rank. -/
theorem slot (left right i V : ℕ) (h : left+1+right = V) :
    i ≤ left+1 ∧ V ≤ i+right ↔ left+1 = i := by omega

/-- Every vertex whose degree lies in one of these three ranges is classified
    by the two stated cuts. Only lower cuts are needed before exclusion. -/
theorem decode (d c V : ℕ)
    (hV : 0 < V) :
    (d < c → ¬ c ≤ d ∧ ¬ c+V ≤ d) ∧
    (c ≤ d → d < c+V → c ≤ d ∧ ¬ c+V ≤ d) ∧
    (c+V ≤ d → c ≤ d ∧ c+V ≤ d) := by omega

/-- Bounding each bad orbit by the mass cap controls the false-positive rate. -/
theorem charge {ι : Type*} (s : Finset ι) (p : ι → ℝ) (a : ℝ)
    (h : ∀ i ∈ s, p i ≤ a) :
    (∑ i ∈ s, p i) ≤ (s.card : ℝ)*a := by
  simpa using Finset.sum_le_sum h

#print axioms exclusion
#print axioms slot
#print axioms decode
#print axioms charge

end NeutralDecoder
