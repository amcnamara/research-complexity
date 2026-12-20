import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueTester

/-- On one cell, mass outside S can be charged at its whole value.
Splitting by the clipping bit then leaves a valid upper bound. -/
theorem splitCell (inside outside cap more : ℝ) (h : 0 ≤ outside) :
    max (inside + outside - cap) 0 - outside ≤
      max (inside - cap) 0 + max (outside - more) 0 := by
  rw [sub_le_iff_le_add]
  have h1 := le_max_left (inside - cap) (0 : ℝ)
  have h2 := le_max_right (inside - cap) (0 : ℝ)
  have h3 := le_max_right (outside - more) (0 : ℝ)
  apply max_le <;> linarith

/-- Combine the event-bit divergence and the cardinality bound. -/
theorem summaryCharge (gap cutoff event info exponent count : ℝ)
    (pos : 0 < exponent)
    (score : gap ≤ event + cutoff)
    (rare : event ≤ count * cutoff)
    (charge : event * exponent - 1 ≤ info) :
    gap ≤ cutoff + min (count * cutoff) ((info+1)/exponent) := by
  rw [add_comm] at score
  refine score.trans (add_le_add (le_refl _) (le_min rare ?_))
  rw [le_div_iff₀ pos]
  linarith

#print axioms splitCell
#print axioms summaryCharge
end ValueTester
