import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Certificates for the dual test. C is a clique that survives the
pruning, S consists of certified inactive vertices. Every pair has an
endpoint outside C, and none of its endpoints consumes a singleton. -/
open Finset
namespace CoreGrowth

theorem budget {V E : Type} [DecidableEq V] [Fintype V]
    (S C : Finset V) (M : Finset E) (u w : E → V)
    (inactive : Disjoint S C)
    (left : ∀ i ∈ M, u i ∉ S) (right : ∀ i ∈ M, w i ∉ S)
    (miss : ∀ i ∈ M, u i ∉ C ∨ w i ∉ C)
    (apart : ∀ i ∈ M, ∀ j ∈ M, ∀ x, (x = u i ∨ x = w i) →
      (x = u j ∨ x = w j) → i = j) :
    S.card + M.card + C.card ≤ Fintype.card V := by
  let f (i : E) := if u i ∈ C then w i else u i
  have endpt (i : E) : f i = u i ∨ f i = w i := by
    unfold f
    split <;> simp
  have small : M.card ≤ (univ \ (S ∪ C)).card := by
    apply card_le_card_of_injOn f
    · intro i hi
      simp only [mem_coe,mem_sdiff,mem_univ,mem_union,true_and,not_or]
      unfold f
      split
      · next h => exact ⟨right i hi, (miss i hi).resolve_left (not_not.mpr h)⟩
      · next h => exact ⟨left i hi,h⟩
    · intro i hi j hj eq
      exact apart i hi j hj (f i) (endpt i) (eq.symm ▸ endpt j)
  rw [card_sdiff (subset_univ _),card_univ,card_union_of_disjoint inactive] at small
  have h := card_le_univ (S ∪ C)
  rw [card_union_of_disjoint inactive] at h
  omega

/-- Count equally likely partitions, clearing denominators in the
expected hit count. Every trial is bounded by r, and a failed trial
has at most r/(8g) hits. -/
theorem tail {T : Type} (a : Finset T) (h : T → Nat) (r g : Nat)
    (rp : 0 < r) (all : ∀ i ∈ a, h i ≤ r)
    (avg : 3 * r * a.card ≤ 8*g*(∑ i ∈ a, h i)) :
    a.card ≤ 4*g*(a.filter (fun i => r < 8*g*h i)).card := by
  have upper : 8*g*(∑ i ∈ a, h i) ≤ ∑ i ∈ a,
      (r + if r < 8*g*h i then 8*g*r else 0) := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    split
    · exact (Nat.mul_le_mul_left _ (all i hi)).trans (Nat.le_add_left ..)
    · omega
  rw [sum_add_distrib,← sum_filter,sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul] at upper
  apply Nat.le_of_mul_le_mul_left _ rp
  linarith only [avg,upper]

/-- Union bound after conditioning on a designated pair being internal.
There are 8b colours. A different pair has probability 1/g² of
joining that group before testing its four colour comparisons. -/
theorem retain (r b g : Nat) (b1 : 1 ≤ b) (fit : r ≤ b*g^2) :
    g^2 + 4*r + 3*b*g^2 ≤ 8*b*g^2 := by
  have aux := Nat.mul_le_mul_right (g^2) b1
  linarith

#print axioms budget
#print axioms tail
#print axioms retain
end CoreGrowth
