import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LastLabels

/-- Within one rank, firing persists. A genuine negative rail at a hit
    therefore prevents a same-rank extension in its named direction. -/
theorem forceRaise (b r f g : ℕ)
    (hit : f = 1) (ordered : 2*b+f ≤ 2*r+g) (bit : g ≤ 1)
    (forbidden : r = b → g = 1 → False) : b < r := by
  by_contra! h
  exact forbidden (by omega) (by omega)

/-- An exposing fraction rho at n random prefixes pays for all votes there.
    Only the final comparison needs the one-sided hard task. -/
theorem lastComparison (n rho p q start finish failure err : ℝ)
    (pos : 0 < n*rho) (hq : 0 ≤ q)
    (steps : n*rho*p ≤ finish-start) (hard : finish ≤ failure + err) :
    p - q + (start - failure)/(n*rho) ≤ err/(n*rho) := by
  rw [← le_sub_iff_add_le, ← sub_div, le_div_iff₀ pos]
  linarith [mul_nonneg pos.le hq]

/-- Sparse truthful inputs suffice since the accepting computation
    is monotone in all supplied rails. -/
theorem honest {α : Type} [Preorder α] (f : α → ℕ) (hf : Monotone f)
    (sparse actual needed : α) (lo : needed ≤ sparse)
    (hi : sparse ≤ actual) (used : f needed = f actual) :
    f sparse = f actual := by
  exact le_antisymm (hf hi) (le_trans (le_of_eq used.symm) (hf lo))

#print axioms forceRaise
#print axioms lastComparison
#print axioms honest
end LastLabels
