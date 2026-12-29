import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int

/-!
A reference word and an arbitrary finite collection of other words.
The reply only has to agree on coordinates where all words agree.
For a subset T of the other indices take the reference word plus
the XOR of their differences from the reference, an odd sum.
-/
namespace GrowingChoice
open Finset
open scoped Classical

def sign (b c : Bool) : ℤ := if b = c then 1 else -1

variable {I J : Type}

def score (T : Finset I) (ref reply : Bool) (others : I → Bool) : ℤ :=
  sign reply ref * ∏ i ∈ T, sign (others i) ref

theorem column (S : Finset I) (ref reply : Bool) (other : I → Bool)
    (legal : (∀ i ∈ S, other i = ref) → reply = ref) :
    ∑ T ∈ S.powerset, score T ref reply other =
      ∑ _T ∈ S.powerset, (if ∀ i ∈ S, other i = ref then (1 : ℤ) else 0) := by
  by_cases h : ∀ i ∈ S, other i = ref
  · apply sum_congr rfl
    intro T ht
    have sub := mem_powerset.mp ht
    have one : ∏ i ∈ T, sign (other i) ref = 1 := by
      apply prod_eq_one
      intro i hi
      simp [sign, h i (sub hi)]
    unfold score
    rw [one, if_pos h, legal h]
    simp [sign]
  · have diff : ∃ i ∈ S, other i ≠ ref := by
      apply Classical.byContradiction
      intro nothing
      exact h (fun i hi => by
        by_contra neq
        exact nothing ⟨i, hi, neq⟩)
    obtain ⟨i, hi, ne⟩ := diff
    have zero : ∏ j ∈ S, (1 + sign (other j) ref) = 0 :=
      prod_eq_zero hi (by simp [sign, ne])
    unfold score
    rw [← mul_sum, ← prod_one_add, zero]
    simp [h]

theorem one_sum (S : Finset I) (P : Finset J) (ref reply : J → Bool)
    (other : J → I → Bool)
    (legal : ∀ j ∈ P, (∀ i ∈ S, other j i = ref j) → reply j = ref j) :
    ∃ T ∈ S.powerset,
      ((P.filter fun j => ∀ i ∈ S, other j i = ref j).card : ℤ) ≤
        ∑ j ∈ P, score T (ref j) (reply j) (other j) := by
  have ne : S.powerset.Nonempty := ⟨∅, mem_powerset.mpr (empty_subset _)⟩
  apply exists_le_of_sum_le ne
  apply le_of_eq
  simp only [← sum_boole]
  rw [sum_comm, sum_comm (s := S.powerset) (t := P)]
  apply sum_congr rfl
  intro j hj
  exact (column S (ref j) (reply j) (other j) (legal j hj)).symm

#print axioms column
#print axioms one_sum
end GrowingChoice
