import Mathlib.Tactic.Linarith

namespace CheckQuarticIncidence

theorem exponent (m c f d h : ℤ)
    (edges : 4 * m + 1 = m + f + c + h) :
    2 * (f - 3 * m) + c - d = 2 - c - d - 2 * h := by
  linarith

theorem forcedTree (m c f d h : ℤ)
    (edges : 4 * m + 1 = m + f + c + h)
    (live : 1 ≤ c) (cycles : 0 ≤ d) (excess : 0 ≤ h)
    (fluctuates : 1 ≤ 2 * (f - 3 * m) + c - d) :
    c = 1 ∧ d = 0 ∧ h = 0 ∧ f = 3 * m := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem pointedBranches (total paths roots : ℤ)
    (oneExit : total = paths + roots)
    (insertion : 4 ≤ total) (uniqueStrand : roots ≤ 1) :
    3 ≤ paths := by
  linarith

theorem promotion (f c m : ℤ)
    (forest : 4 * m + 1 = m + f + c)
    (two : c = 2) :
    f + 7 = 3 * (m + 2) := by
  linarith

#print axioms exponent
#print axioms forcedTree
#print axioms pointedBranches
#print axioms promotion
end CheckQuarticIncidence
