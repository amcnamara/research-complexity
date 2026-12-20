import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BranchControl

theorem badCost {d e p : ℝ} (bad : d ≤ e) :
    p ≤ |d-p| + e := by
  linarith [neg_le_abs (d-p)]

/-- If a vanishing linear combination forces the retained block mass to be
at most the outside mass, every coefficient has to vanish. -/
theorem dominance {ι : Type*} (s : Finset ι) (d e c : ι → ℝ)
    (good : ∀ i ∈ s, e i < d i)
    (vanishes : ∑ i ∈ s, |c i| * d i ≤ ∑ i ∈ s, |c i| * e i) :
    ∀ i ∈ s, c i = 0 := by
  intro i hi
  by_contra h
  have strict : ∑ j ∈ s, |c j| * e j < ∑ j ∈ s, |c j| * d j :=
    Finset.sum_lt_sum (fun j hj => mul_le_mul_of_nonneg_left (good j hj).le (abs_nonneg _))
      ⟨i, hi, mul_lt_mul_of_pos_left (good i hi) (abs_pos.mpr h)⟩
  exact (not_lt.mpr vanishes) strict

#print axioms badCost
#print axioms dominance
end BranchControl
