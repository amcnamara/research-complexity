import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PosteriorCost

/-- Conditional total correlation decreases on average up to the
    information in the newly supplied flag. -/
theorem flag (single joint singleAfter jointAfter paid : ℝ)
    (less : singleAfter ≤ single) (budget : joint - jointAfter ≤ paid) :
    singleAfter - jointAfter ≤ single - joint + paid := by linarith

/-- The bivariate entropy deficit is the sum of the membership
    deficit and the conditional letter deficit. -/
theorem mixed (s x sx sb xb sxb ctx condCost : ℝ)
    (ctxLower : sxb - xb ≤ ctx)
    (defect : (sx - s) - (sxb - sb) ≤ condCost)
    (tc : xb ≤ x) :
    sx - x - ctx ≤ s - sb + condCost := by linarith

/-- Independent-input retention uses the selected marginal prices.
    Residual correlation in both branches survives in the budget. -/
theorem reserve (β r base a selected discarded extra : ℝ)
    (b : 0 ≤ β) (low : base ≤ a)
    (charge : β * (a + selected) + (1-β) * discarded ≤ β*r + extra) :
    β * selected + (1-β) * discarded ≤ β * (r-base) + extra := by
  linarith [mul_le_mul_of_nonneg_left low b]

/-- Upgrade a mixed auxiliary to a common first price. -/
theorem upgrade (q t l r a b : ℝ) (lp : 0 < l) (lc : l ≤ 1)
    (available : q + t ≤ r) (remaining : t ≤ a) (mix : l * b ≤ t) :
    q + b ≤ r + (1/l-1)*a := by
  have h : (q+b)*l ≤ r*l + (1-l)*a := by
    linarith [mul_le_mul_of_nonneg_left available lp.le,
      mul_le_mul_of_nonneg_left remaining (sub_nonneg.mpr lc)]
  apply le_of_mul_le_mul_right _ lp
  convert h using 1
  field_simp

theorem forward (l f baseline p : ℝ) (lc : l < 1)
    (mix : l * baseline + (1-l)*p ≤ f) :
    p ≤ f + l*(f-baseline)/(1-l) := by
  rw [← sub_le_iff_le_add', le_div_iff₀ (sub_pos.mpr lc)]
  linarith

#print axioms flag
#print axioms mixed
#print axioms reserve
#print axioms upgrade
#print axioms forward
end PosteriorCost
