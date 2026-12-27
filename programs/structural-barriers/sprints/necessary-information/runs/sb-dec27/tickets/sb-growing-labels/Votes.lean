import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

/-! The exceptional-list count in gates.md and the dual shattering
    bound for rounding in sampling.md. -/

namespace GrowingVotes

open Finset

variable {X Z L : Type} {P : X → Z → Prop} {n t k a R : ℕ}

def Tri (P : X → Z → Prop) (x : Fin n → X) (z : Fin n → Z) : Prop :=
  (∀ i, P (x i) (z i)) ∧ ∀ i j, i < j → ¬P (x i) (z j)

def Bounded (P : X → Z → Prop) (R : ℕ) : Prop :=
  ∀ m (x : Fin m → X) (z : Fin m → Z), Tri P x z → m ≤ R

/-- In each permitted repair column at least a votes are wrong. In a
    triangular list each sampled label can be absent on at most k columns.
    Positions are counted separately, even for repeated labels. -/
theorem repair_bound (x : Fin n → X) (z : Fin n → Z) (tri : Tri P x z)
    (h : X → L) (vote : Fin t → L) (decode : L → Z → Bool) (answer : Z → Bool)
    (legal : ∀ i w, P w (z i) → decode (h w) (z i) = answer (z i))
    (absent : ∀ j (u : Finset (Fin n)),
      (∀ i ∈ u, ∀ w, P w (z i) → h w ≠ vote j) →
      (∀ i ∈ u, P (x i) (z i)) →
      (∀ i ∈ u, ∀ l ∈ u, i < l → ¬P (x i) (z l)) → u.card ≤ k)
    (repair : ∀ i, a ≤ (univ.filter fun j =>
      decode (vote j) (z i) ≠ answer (z i)).card) :
    n * a ≤ t * k := by
  let wrong (i : Fin n) (j : Fin t) := decode (vote j) (z i) ≠ answer (z i)
  have perPos (j : Fin t) : (univ.filter fun i => wrong i j).card ≤ k := by
    apply absent j
    · intro i hi w hit he
      have correct := legal i w hit
      rw [he] at correct
      exact (mem_filter.mp hi).2 correct
    · exact fun i _ => tri.1 i
    · exact fun i _ l _ => tri.2 i l
  calc
    n * a = ∑ _i : Fin n, a := by simp
    _ ≤ ∑ i : Fin n, (univ.filter fun j => wrong i j).card :=
      sum_le_sum (fun i _ => repair i)
    _ = ∑ j : Fin t, (univ.filter fun i => wrong i j).card := by
      simp only [card_filter]
      rw [sum_comm]
    _ ≤ ∑ _j : Fin t, k := sum_le_sum (fun j _ => perPos j)
    _ = t * k := by simp

/-- Leaf i consists of the suppliers missing all questions in E i.
    Only the co-singleton traces of a shattered list are needed. -/
theorem leaf_bound (bound : Bounded P R) (E : Fin n → Z → Prop)
    (patterns : ∀ i, ∃ w : X, (¬∀ z, E i z → ¬P w z) ∧
      ∀ j, i ≠ j → ∀ z, E j z → ¬P w z) : n ≤ R := by
  classical
  choose x ex other using patterns
  have hit : ∀ i, ∃ z, E i z ∧ P (x i) z := by
    intro i
    by_contra none
    exact ex i (fun z hz h => none ⟨z, hz, h⟩)
  choose z mem diag using hit
  exact bound n x z ⟨diag, fun i j ij => other i j (ne_of_lt ij) (z j) (mem j)⟩

#print axioms repair_bound
#print axioms leaf_bound

end GrowingVotes
