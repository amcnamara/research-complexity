import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace ValueThreePrices

/-- Causal table dual. The first marginal assigns mass s to answer 2.
The first two terms use observation rows 00 and 01. -/
theorem dual (u v w e s : ℝ)
    (absent : u ≤ (9999/100)*(1-s)+99*s)
    (next : v ≤ (1/100)*(1-s)+s)
    (initial : w ≤ 101/100)
    (test : 2692/9 ≤ u+v+w+399*e) :
    178291/359100 ≤ e := by
  linarith

/-- One exact tolerance lies strictly above the three constructive
errors and below the fixed table optimum. -/
theorem comparisons :
    let r : ℝ := 178291/359100
    let e := r - 1/1000000
    296/597 < e ∧ 18067309/36450000 < e ∧
      (1-1/100000)*r+(1/100000)/3 < e ∧ e < r ∧
      23/27-e-(1/3+1/100) > 1/100 ∧
      (2:ℝ)/100000 < 2/(3*100^2) := by
  norm_num

#print axioms dual
#print axioms comparisons
end ValueThreePrices
