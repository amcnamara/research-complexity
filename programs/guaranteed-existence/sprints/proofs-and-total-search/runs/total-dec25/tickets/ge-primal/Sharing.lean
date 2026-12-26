import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- Signed ORD. The comparison matrix has ones on its diagonal so that a
   product over a block already excludes the vertex's self-comparison.
   Complementarity suffices; integrality of entries could be relaxed. -/
namespace Sharing
open Finset

variable {V : Type*} [DecidableEq V]

structure Comparison (V : Type*) where
  edge : V → V → ℤ
  diag : ∀ i, edge i i = 1
  flip : ∀ {i j}, i ≠ j → edge j i = 1 - edge i j

variable (t : Comparison V) {B R S : Finset V} {i r : V}

def wins (S : Finset V) (i : V) := ∏ j ∈ S, t.edge i j

def miss (S : Finset V) := 1 - ∑ i ∈ S, wins t S i

def mixed (S : Finset V) (i r : V) :=
  ∑ k ∈ S, wins t S k *
    (t.edge k i * t.edge i r * t.edge r k + t.edge k r * t.edge r i * t.edge i k)

lemma withVertex (hi : i ∉ S) (k : V) :
    wins t (insert i S) k = t.edge k i * wins t S k :=
  prod_insert hi

lemma oneMore (hi : i ∉ S) :
    miss t (insert i S) =
      1 - wins t S i - ∑ k ∈ S, t.edge k i * wins t S k := by
  unfold miss
  rw [sum_insert hi]
  simp only [withVertex t hi, t.diag, one_mul, sub_add_eq_sub_sub]

lemma change (hi : i ∉ S) :
    miss t (insert i S) - miss t S =
      (∑ k ∈ S, wins t S k * t.edge i k) - wins t S i := by
  rw [oneMore t hi]
  unfold miss
  have e : (∑ k ∈ S, t.edge k i * wins t S k) =
      (∑ k ∈ S, wins t S k) - ∑ k ∈ S, wins t S k * t.edge i k := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro k hk
    rw [t.flip (show i ≠ k from fun h => hi (h.symm ▸ hk))]
    ring
  rw [e]
  ring

/-- Equation (2), with the shared term unguarded. -/
theorem split (h : Disjoint B R) :
    miss t (B ∪ R) = miss t R +
      (∑ i ∈ B, wins t B i * (miss t (insert i R) - miss t R)) +
      ∑ j ∈ R, wins t R j * miss t (insert j B) := by
  have l : (∑ i ∈ B, wins t B i * (miss t (insert i R) - miss t R)) =
      (∑ i ∈ B, ∑ j ∈ R, wins t B i * (wins t R j * t.edge i j)) -
        ∑ i ∈ B, wins t (B ∪ R) i := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro i hi
    rw [change t (disjoint_left.mp h hi), mul_sub, mul_sum]
    simp only [wins, prod_union h]
  have rr : (∑ j ∈ R, wins t R j * miss t (insert j B)) =
      (∑ j ∈ R, wins t R j) - (∑ j ∈ R, wins t (B ∪ R) j) -
      ∑ j ∈ R, ∑ i ∈ B, wins t B i * (wins t R j * t.edge i j) := by
    rw [← sum_sub_distrib, ← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro j hj
    rw [oneMore t (disjoint_left.mp h.symm hj), mul_sub, mul_sub, mul_one, mul_sum]
    have e : wins t (B ∪ R) j = wins t R j * wins t B j := by
      simp only [wins, prod_union h, mul_comm]
    rw [e]
    congr 1
    refine sum_congr rfl ?_
    intro i _
    ring
  rw [l, rr, sum_comm (s := B) (t := R)]
  unfold miss
  rw [sum_union h]
  ring

/-- Equation (3), including both orientations, with no promise on S. -/
theorem insertion (hi : i ∉ S) (hr : r ∉ S) (hne : i ≠ r) :
    miss t (insert i (insert r S)) - miss t (insert r S) =
      t.edge i r * (miss t (insert i S) - miss t (insert r S)) + mixed t S i r := by
  have e : (∑ k ∈ S, wins t (insert r S) k * t.edge i k) =
      t.edge i r * ((∑ k ∈ S, wins t S k * t.edge i k) -
        ∑ k ∈ S, wins t S k * t.edge r k) + mixed t S i r := by
    unfold mixed
    rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl ?_
    intro k hk
    rw [withVertex t hr, t.flip hne, t.flip (show i ≠ k from fun h => hi (h.symm ▸ hk)),
        t.flip (show r ≠ k from fun h => hr (h.symm ▸ hk))]
    ring
  rw [change t (show i ∉ insert r S by simp [hi, hne]), sum_insert hr, e,
      withVertex t hr, withVertex t hr, t.diag]
  have aux (a b c : ℤ) : a - b = (a - c) - (b - c) := by ring
  rw [aux (miss t (insert i S)) (miss t (insert r S)) (miss t S),
    change t hi, change t hr]
  ring

#print axioms split
#print axioms insertion
end Sharing
