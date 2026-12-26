import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-! Counting crossing demands on paths with congestion. A cut at stage i is
allowed to delete old edges. Every remaining crossing visits a new edge. -/

open Finset

namespace Routing

variable {k : ℕ} {E I : Type} [Fintype E] [DecidableEq E]

def fresh (used : Fin k → Finset E) (i : Fin k) : Finset E :=
  (used i).filter (fun e => ∀ j : Fin k, j < i → e ∉ used j)

omit [Fintype E] in
lemma disjoint_fresh (used : Fin k → Finset E) :
    (↑(univ : Finset (Fin k)) : Set (Fin k)).PairwiseDisjoint (fresh used) := by
  intro i _ j _ h
  apply Finset.disjoint_left.mpr
  intro e hi hj
  obtain ⟨a, b⟩ := mem_filter.mp hi
  obtain ⟨c, d⟩ := mem_filter.mp hj
  rcases lt_or_gt_of_ne h with lt | gt
  · exact d i lt a
  · exact b j gt c

/-- W i is a list without repeats of logical edges crossing the partition at i.
For each such edge choose one physical edge on its route at a crossing. -/
theorem sum_crossings (used cut : Fin k → Finset E) (W : Fin k → Finset I)
    (wire : Fin k → I → E) (γ : ℕ)
    (uses : ∀ i, ∀ x ∈ W i, wire i x ∈ used i)
    (crosses : ∀ i, ∀ x ∈ W i, ∀ j, j < i → wire i x ∈ used j → wire i x ∈ cut i)
    (cap : ∀ i e, #((W i).filter (fun x => wire i x = e)) ≤ γ) :
    ∑ i, #(W i) ≤ γ * (Fintype.card E + ∑ i, #(cut i)) := by
  have local_bound (i : Fin k) : #(W i) ≤ γ * (#(fresh used i) + #(cut i)) := by
    have maps : (W i : Set I).MapsTo (wire i) (↑(fresh used i ∪ cut i) : Set E) := by
      intro x hx
      apply mem_union.mpr
      by_cases hc : wire i x ∈ cut i
      · exact Or.inr hc
      · exact Or.inl (mem_filter.mpr ⟨uses i x hx, fun j hj h => hc (crosses i x hx j hj h)⟩)
    rw [card_eq_sum_card_fiberwise maps]
    apply le_trans (sum_le_sum (fun e _ => cap i e))
    rw [sum_const_nat (m := γ) (fun _ _ => rfl), mul_comm]
    exact Nat.mul_le_mul_left _ (card_union_le ..)
  have total : ∑ i, #(fresh used i) ≤ Fintype.card E := by
    rw [← card_biUnion (disjoint_fresh used)]
    exact card_le_univ _
  apply le_trans (sum_le_sum (s := univ) fun i _ => local_bound i)
  rw [← mul_sum, sum_add_distrib]
  exact Nat.mul_le_mul_left _ (Nat.add_le_add_right total _)

#print axioms sum_crossings

end Routing
