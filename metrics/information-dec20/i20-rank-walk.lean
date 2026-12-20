import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace RankWalk

/-- The difference is the only quantity sensitive to the modular overlap.
The unobserved split leaves the same total even after wraparound. -/
theorem conserve (a g b c : ℝ) (hg : g^2 = a-1) (hb : b^2 = 1/4) :
    (g^2 + b^2 - 2*g*b*c) + (g^2 + b^2 + 2*g*b*c + 3/2) = 2*a := by
  linarith

theorem exactSplit (a g b c : ℝ) (hg : g^2 = a-1) (hb : b^2 = 1/4)
    (overlap : g*c = b) :
    (g^2 + b^2 - 2*g*b*c = a-5/4) ∧ (g^2 + b^2 + 2*g*b*c + 3/2 = a+5/4) := by
  constructor <;> linarith [congrArg (fun x : ℝ => 2*b*x) overlap]

/-- Bound on the off-origin squared Frobenius sum, allowing a doubled
coefficient at every absolute index of at least three. -/
theorem gramBudget :
    2 * (16/9 : ℝ) * (1/7 + 3/(64*7)) < 1 := by norm_num

#print axioms conserve
#print axioms exactSplit
#print axioms gramBudget
end RankWalk
