import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Order.Fin.Basic

/-! Weighted rectangles on the supplier and question sets of a node.
Each touched block supplies one witness. The same event of deletion
bounds the lost weight and preserves every required pair of the child. -/

namespace WeightCharge

open Finset
open scoped Classical

variable {I X Z : Type} [Fintype I]

noncomputable def atPair (L : I → X → Prop) (R : I → Z → Prop)
    (x : X) (z : Z) : Finset I := univ.filter fun i => L i x ∧ R i z

noncomputable def drop (R : I → Z → Prop) (E : Z → Prop) : Finset I :=
  univ.filter fun i => ∃ z, E z ∧ R i z

/-- One representative and one question for each touched block, in order.
They may have arbitrary gaps among the other blocks at the node. -/
theorem charge {P : X → Z → Prop} (L : I → X → Prop) (R : I → Z → Prop)
    (w : I → ℝ) (nonneg : ∀ i, 0 ≤ w i)
    (complete : ∀ i x z, L i x → R i z → P x z)
    (covered : ∀ x z, P x z → 1 ≤ ∑ i ∈ atPair L R x z, w i)
    (E : Z → Prop) {n : ℕ} (x : Fin n → X) (z : Fin n → Z)
    (touch : ∀ j, E (z j)) (ok : ∀ j, P (x j) (z j))
    (fresh : ∀ j k, j < k → ¬P (x j) (z k)) :
    (n : ℝ) + ∑ i ∈ (drop R E)ᶜ, w i ≤ ∑ i, w i := by
  let B (j : Fin n) := atPair L R (x j) (z j)
  have apart (j k : Fin n) (hlt : j < k) : Disjoint (B j) (B k) := by
    refine disjoint_left.mpr ?_
    intro i hj hk
    exact fresh j k hlt (complete i _ _ (mem_filter.mp hj).2.1 (mem_filter.mp hk).2.2)
  have pairwise : (↑(univ : Finset (Fin n)) : Set (Fin n)).PairwiseDisjoint B := by
    intro j _ k _ hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact apart j k h
    · exact (apart k j h).symm
  have sub : univ.biUnion B ⊆ drop R E := by
    intro i hi
    obtain ⟨j, _, hit⟩ := mem_biUnion.mp hi
    exact mem_filter.mpr ⟨mem_univ _, z j, touch j, (mem_filter.mp hit).2.2⟩
  have bound : (n : ℝ) ≤ ∑ i ∈ drop R E, w i := by
    calc
      (n : ℝ) = ∑ _j : Fin n, (1 : ℝ) := by simp
      _ ≤ ∑ j : Fin n, ∑ i ∈ B j, w i := sum_le_sum fun j _ => covered _ _ (ok j)
      _ = ∑ i ∈ univ.biUnion B, w i := (sum_biUnion pairwise).symm
      _ ≤ ∑ i ∈ drop R E, w i :=
        sum_le_sum_of_subset_of_nonneg sub fun i _ _ => nonneg i
  exact (add_le_add_right bound _).trans_eq (sum_add_sum_compl (drop R E) w)

/-- If all labels in S fail on E, every supplier sent to that child
keeps every rectangle incident to it. Parameters y and c are fixed. -/
theorem retained {A : Type} (P : X → Z → Prop) (L : I → X → Prop) (R : I → Z → Prop)
    (complete : ∀ i x z, L i x → R i z → P x z)
    (Q : Z → Prop) (beta : X → A) (target : Z → Bool) (out : A → Z → Bool)
    (exactness : ∀ x z, P x z → Q z → out (beta x) z = target z)
    (S : A → Prop) (E : Z → Prop)
    (bad : ∀ z, E z → Q z ∧ ∀ a, S a → out a z ≠ target z)
    (x : X) (child : S (beta x)) (z : Z) :
    atPair L R x z ⊆ (drop R E)ᶜ := by
  intro i hi
  apply mem_compl.mpr
  intro h
  obtain ⟨v, hv, hr⟩ := (mem_filter.mp h).2
  have ok := complete i x v (mem_filter.mp hi).2.1 hr
  exact (bad v hv).2 _ child (exactness x v ok (bad v hv).1)

#print axioms charge
#print axioms retained

end WeightCharge
