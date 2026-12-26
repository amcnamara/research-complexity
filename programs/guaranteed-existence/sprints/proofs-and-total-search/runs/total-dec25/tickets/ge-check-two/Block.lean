import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Pointwise algebra for the two recursive steps. Work over the integers with
diagonal entries set to one. Off-diagonal complementary entries suffice.
-/
namespace TournamentCheck

open Finset

variable {V : Type*} [DecidableEq V] (x : V → V → ℤ)

/-- Compare i against all of S, even if i is external to S. -/
def wins (S : Finset V) (i : V) : ℤ := ∏ j ∈ S, x i j

def defect (S : Finset V) : ℤ := 1 - ∑ i ∈ S, wins x S i

theorem extendWins {S : Finset V} {u : V} (hu : u ∉ S) (i : V) :
    wins x (insert u S) i = wins x S i * x i u := by
  rw [wins, prod_insert hu, wins, mul_comm]

theorem extendDefect (diag : ∀ i, x i i = 1) {S : Finset V} {u : V} (hu : u ∉ S) :
    defect x (insert u S) = 1 - wins x S u - ∑ k ∈ S, wins x S k * x k u := by
  rw [defect, sum_insert hu]
  simp_rw [extendWins x hu, diag u, mul_one]
  ring

/-- A shared correction for every possible winner of the other block. -/
theorem split (diag : ∀ i, x i i = 1) (opp : ∀ i j, i ≠ j → x i j + x j i = 1)
    {A B : Finset V} (h : Disjoint A B) :
    defect x (A ∪ B) = defect x B +
      (∑ i ∈ A, wins x A i * (defect x (insert i B) - defect x B)) +
      ∑ j ∈ B, wins x B j * defect x (insert j A) := by
  have left :
      (∑ i ∈ A, wins x A i * (defect x (insert i B) - defect x B)) =
      (∑ i ∈ A, ∑ j ∈ B, wins x A i * (wins x B j * x i j)) -
        ∑ i ∈ A, wins x (A ∪ B) i := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun i hi => ?_
    have hn : i ∉ B := disjoint_left.mp h hi
    rw [extendDefect x diag hn, defect, show wins x (A ∪ B) i =
      wins x A i * wins x B i from prod_union h]
    have change :
        (∑ j ∈ B, wins x B j * x j i) =
          (∑ j ∈ B, wins x B j) - ∑ j ∈ B, wins x B j * x i j := by
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun j hj => ?_
      have neq : j ≠ i := fun he => hn (he ▸ hj)
      rw [eq_sub_of_add_eq (opp j i neq)]
      ring
    rw [change, ← mul_sum]
    ring
  have right :
      (∑ j ∈ B, wins x B j * defect x (insert j A)) =
      (∑ j ∈ B, wins x B j) - (∑ j ∈ B, wins x (A ∪ B) j) -
        ∑ i ∈ A, ∑ j ∈ B, wins x A i * (wins x B j * x i j) := by
    rw [sum_comm (s := A) (t := B), ← sum_sub_distrib, ← sum_sub_distrib]
    refine sum_congr rfl fun j hj => ?_
    have hn : j ∉ A := disjoint_left.mp h.symm hj
    rw [extendDefect x diag hn, show wins x (A ∪ B) j =
      wins x A j * wins x B j from prod_union h]
    have switch :
        (∑ i ∈ A, wins x A i * (wins x B j * x i j)) =
          wins x B j * ∑ i ∈ A, wins x A i * x i j := by
      rw [mul_sum]
      refine sum_congr rfl fun i _ => ?_
      ring
    rw [switch]
    ring
  rw [left, right, defect, sum_union h, defect]
  ring

def mixed (S : Finset V) (u v : V) : ℤ :=
  ∑ k ∈ S, wins x S k * (x k u * x u v * x v k + x k v * x v u * x u k)

/-- Pivot insertion, including the mixed terms for both orientations. -/
theorem pivot (diag : ∀ i, x i i = 1) (opp : ∀ i j, i ≠ j → x i j + x j i = 1)
    {S : Finset V} {u v : V} (hu : u ∉ S) (hv : v ∉ S) (hne : u ≠ v) :
    defect x (insert u (insert v S)) =
      x u v * defect x (insert u S) + x v u * defect x (insert v S) + mixed x S u v := by
  have fresh : u ∉ insert v S := by simp [hne, hu]
  have hm :
      mixed x S u v = x u v * (∑ k ∈ S, wins x S k * x k u) +
        x v u * (∑ k ∈ S, wins x S k * x k v) -
        ∑ k ∈ S, wins x S k * x k v * x k u := by
    rw [mixed, mul_sum, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    refine sum_congr rfl fun k hk => ?_
    have uk : u ≠ k := fun he => hu (he.symm ▸ hk)
    have vk : v ≠ k := fun he => hv (he.symm ▸ hk)
    rw [eq_sub_of_add_eq (opp u k uk), eq_sub_of_add_eq (opp v k vk),
        eq_sub_of_add_eq (opp v u hne.symm)]
    ring
  rw [extendDefect x diag fresh, extendDefect x diag hu, extendDefect x diag hv, hm,
      sum_insert hv]
  simp_rw [extendWins x hv, diag v, mul_one, eq_sub_of_add_eq (opp v u hne.symm)]
  ring

theorem difference (diag : ∀ i, x i i = 1) (opp : ∀ i j, i ≠ j → x i j + x j i = 1)
    {S : Finset V} {u v : V} (hu : u ∉ S) (hv : v ∉ S) (hne : u ≠ v) :
    defect x (insert u (insert v S)) - defect x (insert v S) =
      x u v * (defect x (insert u S) - defect x (insert v S)) + mixed x S u v := by
  rw [pivot x diag opp hu hv hne, eq_sub_of_add_eq (opp v u hne.symm)]
  ring

theorem pair (diag : ∀ i, x i i = 1) (opp : ∀ i j, i ≠ j → x i j + x j i = 1)
    {u v : V} (hne : u ≠ v) : defect x {u, v} = 0 := by
  rw [extendDefect x diag (show u ∉ ({v} : Finset V) by simp [hne])]
  simp only [wins, prod_singleton, sum_singleton, diag, one_mul]
  rw [eq_sub_of_add_eq (opp v u hne.symm)]
  ring

/-- The full block evaluation, with all triangle children represented by
their required values. Expanding them as distinct columns is a separate step. -/
theorem assembled (diag : ∀ i, x i i = 1) (opp : ∀ i j, i ≠ j → x i j + x j i = 1)
    {A S : Finset V} {r : V} (hr : r ∉ S) (hd : Disjoint A (insert r S)) :
    (∑ i ∈ A ∪ insert r S, wins x (A ∪ insert r S) i) +
      (defect x (insert r S) +
       (∑ i ∈ A, wins x A i *
         (x i r * (defect x (insert i S) - defect x (insert r S)) + mixed x S i r)) +
       ∑ j ∈ insert r S, wins x (insert r S) j * defect x (insert j A)) = 1 := by
  have step :
      (∑ i ∈ A, wins x A i *
         (x i r * (defect x (insert i S) - defect x (insert r S)) + mixed x S i r)) =
      ∑ i ∈ A, wins x A i * (defect x (insert i (insert r S)) - defect x (insert r S)) := by
    refine sum_congr rfl fun i hi => ?_
    have out := disjoint_left.mp hd hi
    simp only [mem_insert, not_or] at out
    rw [difference x diag opp out.2 hr out.1]
  rw [step, ← split x diag opp hd, defect]
  ring

#print axioms pair
#print axioms assembled
#print axioms split
#print axioms pivot
#print axioms difference

end TournamentCheck
