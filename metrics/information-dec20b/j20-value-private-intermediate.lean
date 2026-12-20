import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateIntermediate
open Finset Real

/-- Replacing one report in the direct estimator, with other factors fixed. -/
theorem cancel (y x u q p : ℝ) (hu : 0 < u) (hq : 0 < q) :
    y/u + q*(1-y/(u*q))*p - (x/u + q*(1-x/(u*q))*p)
      = (y-x)*(1-p)/u := by
  field_simp
  ring

/-- The numerator of the linear coefficient vanishes at zero mass. -/
theorem linearPart (t : ℝ) (n : ℕ) (h : 0 ≤ t) (h' : t ≤ 1) :
    0 ≤ 1-(1-t)^n ∧ 1-(1-t)^n ≤ min 1 (n*t) := by
  have h0 := sub_nonneg.mpr h'
  have h1 : (1-t)^n ≤ 1 := pow_le_one₀ h0 (by linarith)
  have h2 := one_add_mul_le_pow (show (-2 : ℝ) ≤ -t by linarith) n
  rw [← sub_eq_add_neg] at h2
  refine ⟨by linarith, le_min ?_ ?_⟩
  · linarith [pow_nonneg h0 n]
  · linarith

/-- At fixed counts, merging two symbols pays exactly the joint hit probability. -/
noncomputable def hinge (q x : ℝ) := x-q*(1-exp (-x/q))
theorem merge (q x y : ℝ) :
    hinge q (x+y) - hinge q x - hinge q y =
      q*(1-exp (-x/q))*(1-exp (-y/q)) := by
  unfold hinge
  rw [neg_add, add_div, exp_add]
  ring

/-- Sufficient strict slack in the three exponents in (8) and (10). -/
theorem bands (b l : ℝ) (hb : b < l) (hl : l < 1) :
    l+b < 2 ∧ 2*l+b+4*((1-l)/10) < 3 ∧ l-2 < -b :=
  ⟨by linarith, by linarith, by linarith⟩

#print axioms cancel
#print axioms linearPart
#print axioms merge
#print axioms bands
end PrivateIntermediate
