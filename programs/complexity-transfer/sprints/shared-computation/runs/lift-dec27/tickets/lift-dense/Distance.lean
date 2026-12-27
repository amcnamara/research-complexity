import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Choosing table cells while retaining enough available addresses.
No monotonicity is needed of the forbidden set of sums. -/

namespace DenseDistance
open Finset
variable {I V : Type*} [DecidableEq I]

theorem maximal [Fintype I] [AddCommMonoid V] (col : I → V)
    (allow : Finset I → Prop) (empty : allow ∅) (bad : V → Prop) :
    ∃ P : Finset I, allow P ∧
      (∀ S ⊆ P, S.Nonempty → ¬bad (∑ i ∈ S, col i)) ∧
      ∀ j ∉ P, allow (insert j P) →
        ∃ T ⊆ P, bad (col j + ∑ i ∈ T, col i) := by
  classical
  let good (P : Finset I) := allow P ∧ ∀ S ⊆ P, S.Nonempty → ¬bad (∑ i ∈ S, col i)
  have ne : (univ.powerset.filter good).Nonempty := by
    refine ⟨∅, mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), empty, ?_⟩⟩
    rintro S hs ⟨i, hi⟩
    have impossible := hs hi
    simp at impossible
  obtain ⟨P, hp, lim⟩ := exists_max_image _ card ne
  have ok := (mem_filter.mp hp).2
  refine ⟨P, ok.1, ok.2, ?_⟩
  intro j outside avail
  refine Classical.byContradiction ?_
  intro h
  have g : good (insert j P) := by
    refine ⟨avail, ?_⟩
    intro S sub nz hb
    by_cases hj : j ∈ S
    · apply h
      refine ⟨S.erase j, ?_, ?_⟩
      · intro i hi
        obtain ⟨neq, mem⟩ := mem_erase.mp hi
        exact (mem_insert.mp (sub mem)).resolve_left neq
      · rwa [add_comm, sum_erase_add _ _ hj]
    · apply ok.2 S _ nz hb
      intro i hi
      exact (mem_insert.mp (sub hi)).resolve_left (fun e => hj (e ▸ hi))
  have bound := lim _ (mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), g⟩)
  rw [card_insert_of_not_mem outside] at bound
  omega

/-- With no short zero sum, all sums of at most d entries are distinct. -/
theorem packing [Fintype V] [AddCommGroup V] (two : ∀ v : V, v + v = 0)
    (P : Finset I) (col : I → V) (d : ℕ)
    (far : ∀ S ⊆ P, S.Nonempty → S.card ≤ 2*d → (∑ i ∈ S, col i) ≠ 0) :
    (P.powerset.filter (fun S => S.card ≤ d)).card ≤ Fintype.card V := by
  classical
  rw [← card_univ]
  refine card_le_card_of_injOn (fun S : Finset I => ∑ i ∈ S, col i)
    (fun _ _ => mem_univ _) ?_
  intro A hA B hB eq
  obtain ⟨a, ac⟩ := mem_filter.mp hA
  obtain ⟨b, bc⟩ := mem_filter.mp hB
  let S := (A \ B) ∪ (B \ A)
  have sub : S ⊆ P := union_subset (sdiff_subset.trans (mem_powerset.mp a))
    (sdiff_subset.trans (mem_powerset.mp b))
  have size : S.card ≤ 2*d := by
    have h := card_union_le (A \ B) (B \ A)
    have ha : (A \ B).card ≤ A.card := card_le_card sdiff_subset
    have hb : (B \ A).card ≤ B.card := card_le_card sdiff_subset
    unfold S
    omega
  have same : ∑ i ∈ A \ B, col i = ∑ i ∈ B \ A, col i := by
    rw [← sub_eq_zero, sum_sdiff_sub_sum_sdiff, sub_eq_zero]
    exact eq
  have dis : Disjoint (A \ B) (B \ A) := by
    exact disjoint_left.mpr fun _ hx hy => (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1
  have vanish : ∑ i ∈ S, col i = 0 := by
    unfold S
    rw [sum_union dis, same, two]
  have none : ¬ S.Nonempty := fun hn => far S sub hn size vanish
  ext i
  constructor
  · intro hi
    exact by_contra fun hn => none ⟨i, mem_union_left _ (mem_sdiff.mpr ⟨hi, hn⟩)⟩
  · intro hi
    exact by_contra fun hn => none ⟨i, mem_union_right _ (mem_sdiff.mpr ⟨hi, hn⟩)⟩

#print axioms maximal
#print axioms packing

end DenseDistance
