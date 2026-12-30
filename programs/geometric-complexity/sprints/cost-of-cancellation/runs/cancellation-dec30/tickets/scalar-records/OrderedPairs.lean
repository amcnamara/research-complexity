import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/- The price in one row after fixing the unique active selector.
   For each later coordinate j, prev j lists the earlier coordinates in its order. -/
namespace OrderedPairs
open Finset

variable {I : Type*} (s : Finset I) (prev : I → Finset I) (w : I → I → ℤ)
    (x : I → ℤ) (B : ℤ)

def row : ℤ :=
  (∑ j ∈ s, ∑ i ∈ prev j, w i j * x i * x j) +
    ∑ j ∈ s, ((B - ∑ i ∈ prev j, w i j) - B) * x j

theorem identity :
    row s prev w x B =
    ∑ j ∈ s, ∑ i ∈ prev j, w i j * (x i - 1) * x j := by
  unfold row
  rw [← sum_add_distrib]
  refine sum_congr rfl ?_
  intro j _
  rw [sub_right_comm, sub_self, zero_sub, neg_mul, ← sub_eq_add_neg,
    sum_mul, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro i _
  ring

theorem rowPrefix (hw : ∀ j ∈ s, ∀ i ∈ prev j, 0 < w i j)
    (hx : ∀ i, x i = 0 ∨ x i = 1) :
    row s prev w x B ≤ 0 ∧
    (row s prev w x B = 0 ↔ ∀ j ∈ s, ∀ i ∈ prev j, x j = 1 → x i = 1) := by
  rw [identity]
  have h (j) (hj : j ∈ s) (i) (hi : i ∈ prev j) :
      w i j * (x i - 1) * x j ≤ 0 := by
    have hp := hw j hj i hi
    rcases hx i with h | h <;> rcases hx j with k | k <;>
      simp [h, k, hp.le]
  have hh (j) (hj : j ∈ s) : (∑ i ∈ prev j, w i j * (x i - 1) * x j) ≤ 0 :=
    sum_nonpos (h j hj)
  refine ⟨sum_nonpos hh, ?_⟩
  rw [sum_eq_zero_iff_of_nonpos hh]
  refine forall_congr' fun j ↦ forall_congr' fun hj ↦ ?_
  rw [sum_eq_zero_iff_of_nonpos (h j hj)]
  refine forall_congr' fun i ↦ forall_congr' fun hi ↦ ?_
  have hp := (hw j hj i hi).ne'
  rcases hx i with h | h <;> rcases hx j with k | k <;>
    simp [h, k, hp]

#print axioms identity
#print axioms rowPrefix
end OrderedPairs
