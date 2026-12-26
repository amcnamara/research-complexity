import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Linked
open Finset

def triple (r t : ℕ) : Finset ℕ := {t-r, t, t+r}

def window (r p : ℕ) (left : Bool) (u : ℕ) : Prop :=
  if left then p-r ≤ u ∧ u < p else p < u ∧ u ≤ p+r

instance (r p : ℕ) (left : Bool) : DecidablePred (window r p left) :=
  fun _ => by unfold window; split <;> infer_instance

theorem separate (r : ℕ) (S : Finset ℕ) (loc : ∀ i ∈ S, r ≤ i ∧ i < 2*r) :
    (S : Set ℕ).PairwiseDisjoint (triple r) := by
  intro i hi j hj h
  obtain ⟨_, _⟩ := loc i hi
  obtain ⟨_, _⟩ := loc j hj
  apply disjoint_left.mpr
  intro x hx hy
  simp only [triple, mem_insert, mem_singleton] at hx hy
  omega

theorem one (r p t : ℕ) (left : Bool) (hp : r ≤ p ∧ p < 2*r)
    (ht : r ≤ t ∧ t < 2*r) (ne : p ≠ t) :
    ((triple r t).filter (window r p left)).card = 1 := by
  have f : ∀ u, u ∈ (triple r t).filter (window r p left) ↔
      u = (if left then (if t < p then t else t-r) else
          (if t < p then t+r else t)) := by
    intro u
    simp only [mem_filter, triple, mem_insert, mem_singleton, window]
    split_ifs <;> omega
  exact card_eq_one.mpr ⟨_, Finset.ext fun u => (f u).trans mem_singleton.symm⟩

/-- Arbitrary earlier choices S, without any independence condition. -/
theorem spent (r p : ℕ) (S : Finset ℕ) (loc : ∀ i ∈ S, r ≤ i ∧ i < 2*r)
    (hp : r ≤ p ∧ p < 2*r) (fresh : p ∉ S) (left : Bool) :
    (S.biUnion (triple r)).card = 3*S.card ∧
    ((S.biUnion (triple r)).filter (window r p left)).card = S.card := by
  have ds := separate r S loc
  constructor
  · rw [card_biUnion ds]
    have c (t) (ht : t ∈ S) : (triple r t).card = 3 := by
      have b := loc t ht
      have h : t-r ∉ ({t,t+r} : Finset ℕ) := by simp only [mem_insert, mem_singleton]; omega
      have k : t ∉ ({t+r} : Finset ℕ) := by simp only [mem_singleton]; omega
      rw [triple, card_insert_of_not_mem h, card_insert_of_not_mem k, card_singleton]
    rw [sum_const_nat c, Nat.mul_comm]
  · have df : (S : Set ℕ).PairwiseDisjoint
        (fun t => (triple r t).filter (window r p left)) := by
      intro i hi j hj ne
      exact (ds hi hj ne).mono (filter_subset _ _) (filter_subset _ _)
    rw [filter_biUnion, card_biUnion df]
    have cnt (t) (ht : t ∈ S) := one r p t left hp (loc t ht)
      (fun e => fresh (e.symm ▸ ht))
    rw [sum_const_nat cnt, Nat.mul_one]

/-- A fresh main sees exactly one boundary of another slot.
An already advanced main still sees at least the one indicated here. -/
theorem boundary (d r p q : ℕ) (hp : p < d) (hq : q < d) (ne : p ≠ q) :
    (d-q+r+1 ≤ d-p+r ↔ p < q) ∧
    (1+q+r+1 ≤ 1+p+r ↔ q < p) ∧
    (d-q+r+1 ≤ d-p+r ↔ ¬ 1+q+r+1 ≤ 1+p+r) := by omega

theorem step_cost (b : ℕ) :
    12*b*4 + 18*b*5 + 3*b*9 + 6*b*5 + 6*b*4 + 2*(2*b*5+3*b*4) = 263*b := by omega

theorem budgets (d b T : ℕ) (hd : 12 ≤ d) (fit : 16*(b*T) ≤ d) :
    6*(b*T) ≤ 2*d-2 ∧ 5*(b*T) ≤ 3*d ∧ 263*b*T < 129*d := by
  rw [Nat.mul_assoc]
  omega

#print axioms separate
#print axioms one
#print axioms spent
#print axioms boundary
#print axioms step_cost
#print axioms budgets
end Linked
