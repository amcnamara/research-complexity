import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Count missed changes on the edges from one source. Changing one input
permutes the cube, so the estimate does not assume independent misses. -/

namespace LeadingReview

open Finset

theorem miss_bound {X E : Type} [Fintype X] [DecidableEq E]
    (row : Finset E) (early late : X → Finset E) (flip : E → Equiv.Perm X)
    (sites : ∀ x, late x ⊆ row)
    (pair : ∀ x, ∀ i ∈ late x, ∀ j ∈ late x, i ≠ j → j ∈ early (flip i x)) :
    ∑ x, (late x).card ^ 2 ≤
      (Fintype.card X + ∑ x, (early x).card) * row.card := by
  have point (x) : (late x).card ^ 2 ≤ ∑ i ∈ row, (1 + (early (flip i x)).card) := by
    calc
      _ = ∑ _i ∈ late x, (late x).card := by simp [sq]
      _ ≤ ∑ i ∈ late x, (1 + (early (flip i x)).card) := by
        refine sum_le_sum fun i hi => ?_
        have h : late x ⊆ insert i (early (flip i x)) := by
          intro j hj
          by_cases e : i = j
          · exact mem_insert.mpr (Or.inl e.symm)
          · exact mem_insert.mpr (Or.inr (pair x i hi j hj e))
        rw [add_comm]
        exact (card_le_card h).trans (card_insert_le _ _)
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (sites x) (fun _ _ _ => Nat.zero_le _)
  refine (sum_le_sum (s := univ) (fun x _ => point x)).trans ?_
  rw [sum_comm]
  have shift (i) : ∑ x, (early (flip i x)).card = ∑ x, (early x).card :=
    Equiv.sum_comp (flip i) (fun x => (early x).card)
  simp_rw [sum_add_distrib, shift]
  simp [Nat.add_mul, Nat.mul_add, Nat.mul_comm]

#print axioms miss_bound

end LeadingReview
