import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod

namespace LiveFootprints
open Finset

variable {I J : Type} [DecidableEq I]

-- A predecessor row has two possibly changing names and some private
-- switches in its print. The footprint includes the returned coordinate.
theorem row_bound (owner idle switches : Finset I) (single : I → Finset I)
    (C : ℕ) (a : owner.card ≤ 1) (b : idle.card ≤ 2)
    (c : switches.card ≤ C) (d : ∀ i ∈ switches, (single i).card ≤ 4) :
    (owner ∪ idle ∪ switches ∪ switches.biUnion single).card ≤ 3+5*C := by
  have m := card_biUnion_le_card_mul switches single 4 d
  have first := card_union_le owner idle
  have second := card_union_le (owner ∪ idle) switches
  have last := card_union_le (owner ∪ idle ∪ switches) (switches.biUnion single)
  omega

theorem escape (arms : Finset I) (rows : Finset J) (seen : J → Finset I)
    (B : ℕ) (cap : ∀ j ∈ rows, (seen j).card ≤ B)
    (large : rows.card * (B*B) < arms.card*(arms.card-1)) :
    ∃ a ∈ arms, ∃ b ∈ arms, a ≠ b ∧ ∀ j ∈ rows, a ∉ seen j ∨ b ∉ seen j := by
  classical
  let pairs := fun j => seen j ×ˢ seen j
  let diag := arms.image fun i => (i,i)
  have cost : (rows.biUnion pairs).card ≤ rows.card*(B*B) := by
    apply card_biUnion_le_card_mul
    intro j hj
    rw [show pairs j = seen j ×ˢ seen j from rfl, card_product]
    exact Nat.mul_le_mul (cap j hj) (cap j hj)
  by_contra! bad
  have all : arms ×ˢ arms ⊆ diag ∪ rows.biUnion pairs := by
    rintro ⟨x,y⟩ h
    obtain ⟨hx,hy⟩ := mem_product.mp h
    by_cases eq : x = y
    · subst y
      exact mem_union_left _ (mem_image_of_mem _ hx)
    · obtain ⟨j,hj,a,b⟩ := bad x hx y hy eq
      exact mem_union_right _ (mem_biUnion.mpr ⟨j,hj,mem_product.mpr ⟨a,b⟩⟩)
  have con := (card_le_card all).trans (card_union_le _ _)
  have dc : diag.card ≤ arms.card := card_image_le
  rw [card_product] at con
  rw [Nat.mul_sub_left_distrib, Nat.mul_one] at large
  omega

-- A directed graph with at most d outgoing neighbours per vertex has
-- an independent set retaining at least 1/(2d+1) of the vertices.
theorem sparse (s : Finset I) (out : I → Finset I) (d : ℕ)
    (cap : ∀ i, (out i).card ≤ d) :
    ∃ t ⊆ s, s.card ≤ t.card*(2*d+1) ∧ ∀ i ∈ t, ∀ j ∈ t, i ≠ j → j ∉ out i := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases h : s.Nonempty
    · let pred := fun i => s.filter fun j => i ∈ out j
      have sum : ∑ i ∈ s, (pred i).card ≤ ∑ _i ∈ s, d := by
        calc
          _ = ∑ i ∈ s, ∑ j ∈ s, if i ∈ out j then 1 else 0 := by simp [pred]
          _ = ∑ j ∈ s, ∑ i ∈ s, if i ∈ out j then 1 else 0 := sum_comm
          _ ≤ _ := by
            apply sum_le_sum
            intro j _
            rw [sum_boole, filter_mem_eq_inter]
            exact (card_le_card inter_subset_right).trans (cap j)
      obtain ⟨i,his,low⟩ := exists_le_of_sum_le (f := fun i => (pred i).card)
        (g := fun _ => d) h sum
      let kill := insert i (out i ∪ pred i)
      let rest := s \ kill
      have ihit : i ∈ kill := mem_insert_self _ _
      have miss : i ∉ rest := fun ok => (mem_sdiff.mp ok).2 ihit
      have lt : rest ⊂ s := ⟨sdiff_subset,fun rev => miss (rev his)⟩
      obtain ⟨t,sub,amount,indep⟩ := ih rest lt
      have small : kill.card ≤ 2*d+1 := by
        have bound := (card_union_le (out i) (pred i)).trans (Nat.add_le_add (cap i) low)
        exact (card_insert_le _ _).trans (by omega)
      have no : ∀ j ∈ t, j ∉ out i ∧ i ∉ out j := by
        intro j hj
        obtain ⟨js,ne⟩ := mem_sdiff.mp (sub hj)
        exact ⟨fun a => ne (mem_insert_of_mem (mem_union_left _ a)),
          fun b => ne (mem_insert_of_mem (mem_union_right _ (mem_filter.mpr ⟨js,b⟩)))⟩
      refine ⟨insert i t, insert_subset his (sub.trans lt.1), ?_, ?_⟩
      · have cov : s ⊆ rest ∪ kill := by
          intro j hj
          by_cases e : j ∈ kill
          · exact mem_union_right _ e
          · exact mem_union_left _ (mem_sdiff.mpr ⟨hj,e⟩)
        have size := (card_le_card cov).trans (card_union_le _ _)
        rw [card_insert_of_not_mem (fun e => miss (sub e)), Nat.succ_mul]
        omega
      · intro j hj k hk diff
        rcases mem_insert.mp hj with rfl | a <;> rcases mem_insert.mp hk with rfl | b
        · exact (diff rfl).elim
        · exact (no _ b).1
        · exact (no _ a).2
        · exact indep _ a _ b diff
    · have e := not_nonempty_iff_eq_empty.mp h
      subst s
      exact ⟨∅,Subset.rfl,by simp,by simp⟩

#print axioms row_bound
#print axioms escape
#print axioms sparse
end LiveFootprints
