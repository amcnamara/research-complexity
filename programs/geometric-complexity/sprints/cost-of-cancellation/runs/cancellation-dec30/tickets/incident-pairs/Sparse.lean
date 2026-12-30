import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card

namespace IncidentPairs
open Finset

/-- The same preselected group suffices for every array of choices. -/
theorem sparse {ι : Type} [DecidableEq ι] (I A S : Finset ι)
    (x y : ι → ℝ) (w : ℝ) (sub : S ⊆ A)
    (bound : w ≤ ∑ i ∈ I, if i ∈ A then min (x i) (y i) else x i) :
    w ≤ ∑ i ∈ I, if i ∈ S then y i else x i := by
  refine bound.trans (sum_le_sum ?_)
  intro i _
  by_cases h : i ∈ S
  · rw [if_pos (sub h), if_pos h]
    exact min_le_right _ _
  · rw [if_neg h]
    split
    · exact min_le_left _ _
    · exact le_rfl

/-- Two targets together can obstruct at most two dummy selectors. -/
theorem reserve {ι : Type} (D bad : Finset ι) (large : 3 ≤ D.card)
    (few : bad.card ≤ 2) : ∃ i ∈ D, i ∉ bad := by
  by_contra! h
  have sub : D ⊆ bad := fun i hi => h i hi
  have le := card_le_card sub
  omega

#print axioms sparse
#print axioms reserve
end IncidentPairs
