import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace CliqueCutReview
open Finset

variable {K : Type*} [DecidableEq K]

/-- Extract one coefficient by alternating signs over subsets. -/
theorem coefficient (S A : Finset K) :
    (∑ T ∈ S.powerset, (-1:ℝ)^(S.card + T.card) * (if A ⊆ T then 1 else 0)) =
    if A = S then 1 else 0 := by
  by_cases e : A = S
  · subst A
    rw [sum_eq_single S]
    · simp [pow_add, ← mul_pow]
    · intro T hT ne
      have hn : ¬ S ⊆ T := fun h => ne (Subset.antisymm (mem_powerset.mp hT) h)
      simp [hn]
    · simp
  rw [if_neg e]
  by_cases h : A ⊆ S
  · obtain ⟨a, ha, na⟩ := exists_of_ssubset (show A ⊂ S from
      ⟨h, fun z => e (Subset.antisymm h z)⟩)
    have cancel := sum_powerset_insert (s := S.erase a) (a := a) (not_mem_erase a S)
      (fun T => (-1:ℝ)^(S.card + T.card) * (if A ⊆ T then (1:ℝ) else 0))
    rw [insert_erase ha, ← sum_add_distrib] at cancel
    rw [cancel]
    apply sum_eq_zero
    intro T hT
    have hm : a ∉ T := fun ht => not_mem_erase a S (mem_powerset.mp hT ht)
    simp only [card_insert_of_not_mem hm, subset_insert_iff_of_not_mem na, ← Nat.add_assoc, pow_succ]
    ring
  apply sum_eq_zero
  intro T hT
  have hn : ¬ A ⊆ T := fun hs => h (hs.trans (mem_powerset.mp hT))
  simp [hn]

/-- The samples do not depend on x. Take F to contain every monomial
through the degree bound. -/
theorem reconstruct (F : Finset (Finset K)) (c f : Finset K → ℝ)
    (expansion : ∀ T, f T = ∑ A ∈ F, (if A ⊆ T then (1:ℝ) else 0) * c A)
    (x : Finset K) :
    f x = ∑ S ∈ F, ∑ T ∈ S.powerset,
      ((if S ⊆ x then (1:ℝ) else 0) * (-1:ℝ)^(S.card + T.card)) * f T := by
  rw [expansion x]
  apply sum_congr rfl
  intro S hS
  simp_rw [mul_assoc, ← mul_sum]
  congr 1
  simp_rw [expansion, mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul, coefficient]
  simp [hS]

#print axioms coefficient
#print axioms reconstruct

end CliqueCutReview
