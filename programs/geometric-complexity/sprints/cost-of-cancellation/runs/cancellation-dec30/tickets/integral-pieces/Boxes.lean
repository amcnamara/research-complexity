import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset

namespace IntegralBoxes
open Finset

/-- For each physical inequality i, a set of components J is selected at
    the row of a disjoint cell. B's ties are covered by its components.
    For the same choice, A cannot release any of those tied columns. -/
def label {D X I K : Type} (column : D → X)
    (tied : D → X → Prop) (part : I → K → X → Prop)
    (p : D) (i : I) (J : Finset K) : Prop :=
  (∀ x, tied p x → ∃ k ∈ J, part i k x) ∧
  (∀ k ∈ J, ¬part i k (column p))

theorem boxCount {D X I K : Type}
    (column : D → X) (tied : D → X → Prop) (part : I → K → X → Prop)
    (cells : Finset D) (paid : Finset I) (menus : I → Finset (Finset K))
    (bound : ℕ)
    (valid : ∀ S : Finset D, S ⊆ cells →
      (∀ p ∈ S, ∀ q ∈ S, ¬tied p (column q)) → S.card ≤ bound)
    (certificate : ∀ p ∈ cells, ∃ i ∈ paid, ∃ J ∈ menus i,
      label column tied part p i J) :
    cells.card ≤ ∑ i ∈ paid, (menus i).card * bound := by
  classical
  let group (i : I) (J : Finset K) :=
    cells.filter fun p => label column tied part p i J
  have small (i : I) (J : Finset K) : (group i J).card ≤ bound := by
    apply valid _ (filter_subset _ _)
    intro p hp q hq ht
    obtain ⟨k,hk,hx⟩ := (mem_filter.mp hp).2.1 _ ht
    exact (mem_filter.mp hq).2.2 k hk hx
  have inc : cells ⊆ paid.biUnion (fun i => (menus i).biUnion (group i)) := by
    intro p hp
    obtain ⟨i,hi,J,hJ,h⟩ := certificate p hp
    exact mem_biUnion.mpr ⟨i,hi,mem_biUnion.mpr ⟨J,hJ,mem_filter.mpr ⟨hp,h⟩⟩⟩
  refine (card_le_card inc).trans (card_biUnion_le.trans ?_)
  apply sum_le_sum
  intro i _
  refine card_biUnion_le.trans ?_
  simpa using (sum_le_sum (s := menus i) (fun J _ => small i J))

#print axioms boxCount
end IntegralBoxes
