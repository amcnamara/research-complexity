import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Carriers
open Finset

/-- A uniform final profile receives all inverse choices, accounting for
    the relative number of initial and final profiles. Each factor is
    already normalized by the ratio of the two degree frequencies. -/
theorem backward {I : Type} (s : Finset I) (e : ℝ) (a b : I → ℝ)
    (he : 0 ≤ e) (small : (s.card : ℝ)*e ≤ 1/2)
    (lower : ∀ i ∈ s, 1-e ≤ a i) (upper : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ 1) :
    (∏ i ∈ s, b i) ≤ 2 * ∏ i ∈ s, a i := by
  classical
  have h : 1-(s.card : ℝ)*e ≤ ∏ i ∈ s, a i := by
    clear upper
    induction s using Finset.induction_on with
    | empty => simp
    | @insert x s hx ih =>
      rw [card_insert_of_not_mem hx, Nat.cast_add, Nat.cast_one] at small ⊢
      have hh := lower x (mem_insert_self x s)
      have he' := mul_nonneg (Nat.cast_nonneg (α := ℝ) s.card) he
      have hrec := ih (by linarith) (fun i hi => lower i (mem_insert_of_mem hi))
      have step := mul_le_mul hh hrec (by linarith) (by linarith)
      rw [prod_insert hx]
      nlinarith [mul_nonneg he' he]
  have h' : (∏ i ∈ s, b i) ≤ 1 := by
    clear small h lower
    induction s using Finset.induction_on with
    | empty => simp
    | @insert x s hx ih =>
      rw [prod_insert hx]
      have hh := upper x (mem_insert_self x s)
      have hr := ih (fun i hi => upper i (mem_insert_of_mem hi))
      exact (mul_le_mul_of_nonneg_left hr hh.1).trans (by simpa using hh.2)
  linarith

/-- After a sequence of disjoint changes, starting and ending histogram
    counts differ by twice the number of positive positions. -/
theorem twoEnds {E : Type} [DecidableEq E] (rows : Finset (Finset E))
    (two : ∀ e ∈ rows, e.card = 2) (sep : (rows : Set (Finset E)).PairwiseDisjoint id) :
    (rows.biUnion id).card = rows.card * 2 := by
  rw [card_biUnion sep]
  calc
    _ = ∑ _e ∈ rows, 2 := sum_congr rfl two
    _ = _ := by simp

/-- Two valid messages naming edges, each compared on at least all but
    m erased slots and with at most m errors there, cannot differ. -/
theorem agree {E : Type} [DecidableEq E] (s : Finset E)
    (x y z : E → Bool) (m : ℕ) (U V A B : Finset E)
    (hu : U.card ≤ m) (hv : V.card ≤ m) (ha : A.card ≤ m) (hb : B.card ≤ m)
    (left : ∀ i ∈ s, i ∉ U → i ∉ A → x i = z i)
    (right : ∀ i ∈ s, i ∉ V → i ∉ B → y i = z i)
    (dist : x ≠ y → 4*m < (s.filter (fun i => x i ≠ y i)).card) :
    x = y := by
  by_contra h
  have sub : s.filter (fun i => x i ≠ y i) ⊆ (U ∪ V) ∪ (A ∪ B) := by
    intro i hi
    obtain ⟨hs, hne⟩ := mem_filter.mp hi
    by_contra bad
    simp only [mem_union, not_or] at bad
    exact hne ((left i hs bad.1.1 bad.2.1).trans (right i hs bad.1.2 bad.2.2).symm)
  have bound := card_le_card sub
  have far := dist h
  linarith [card_union_le U V, card_union_le A B, card_union_le (U ∪ V) (A ∪ B)]

#print axioms backward
#print axioms twoEnds
#print axioms agree
end Carriers
