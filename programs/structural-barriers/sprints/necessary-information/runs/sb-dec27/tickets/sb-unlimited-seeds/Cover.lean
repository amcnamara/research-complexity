import Packing

/-! Pick shared ancestors for a single pair of ranks and one group. -/
namespace RareTransition
open Finset
variable {X Y : Type} [DecidableEq X] [DecidableEq Y]
variable (A : Finset X) (B : Finset Y) (E : X → Y → Prop) [DecidableRel E]
    (m : ℕ)

/-- Remove m or more high-degree destinations per selected source.
Count the remaining destinations by edges. -/
theorem greedy (hm : 0 < m)
    (high : ∀ y ∈ B, m^2 ≤ (A.filter fun x => E x y).card) :
    ∃ S : Finset X, ∃ T : Finset Y, S ⊆ A ∧ T ⊆ B ∧
      (S.card + T.card)*m ≤ B.card + A.card ∧
      ∀ y ∈ B, y ∈ T ∨ ∃ x ∈ S, E x y := by
  induction B using Finset.strongInductionOn with
  | _ B ih =>
    by_cases pick : ∃ x ∈ A, m ≤ (B.filter (E x)).card
    · obtain ⟨x,hx,hc⟩ := pick
      let K := B.filter (E x)
      have sub : K ⊆ B := filter_subset _ _
      have count := card_sdiff_add_card_eq_card sub
      have less : B \ K ⊂ B :=
        ssubset_iff_of_subset (show B \ K ⊆ B from sdiff_subset) |>.mpr (by
          obtain ⟨y,hy⟩ := card_pos.mp (hm.trans_le hc)
          exact ⟨y,sub hy,fun h => (mem_sdiff.mp h).2 hy⟩)
      obtain ⟨S,T,hs,ht,bound,hit⟩ := ih (B \ K) less
        (fun y hy => high y (mem_sdiff.mp hy).1)
      refine ⟨insert x S,T,insert_subset hx hs,ht.trans sdiff_subset,?_,?_⟩
      · have ins := card_insert_le x S
        have mul := Nat.mul_le_mul_right m ins
        rw [Nat.add_mul, Nat.one_mul] at mul
        rw [Nat.add_mul] at bound ⊢
        change m ≤ K.card at hc
        omega
      intro y hy
      by_cases hyk : y ∈ K
      · exact Or.inr ⟨x,mem_insert_self _ _,(mem_filter.mp hyk).2⟩
      rcases hit y (mem_sdiff.mpr ⟨hy,hyk⟩) with h|⟨z,hz,h⟩
      · exact Or.inl h
      exact Or.inr ⟨z,mem_insert_of_mem hz,h⟩
    push_neg at pick
    have edges := incidence B A (fun y x => E x y) high
      (b := m) (fun x hx => (pick x hx).le)
    rw [sq, ← Nat.mul_assoc] at edges
    have last := Nat.le_of_mul_le_mul_right edges hm
    exact ⟨∅,B,empty_subset _,Subset.rfl,by simp; omega,fun _ hy => Or.inl hy⟩

theorem cover (hm : 0 < m) :
    ∃ S : Finset X, ∃ T : Finset Y, S ⊆ A ∧ T ⊆ B ∧
      (S.card + T.card)*m ≤ A.card + 2*B.card ∧
      ∀ x ∈ A, (B.filter fun y => E x y ∧ y ∉ T ∧ ¬∃ z ∈ S, E z y).card < m^3 := by
  let H := B.filter fun y => m^2 ≤ (A.filter fun x => E x y).card
  let L := B \ H
  let J := A.filter fun x => m^3 ≤ (L.filter (E x)).card
  have sub : H ⊆ B := filter_subset _ _
  have hj : J ⊆ A := filter_subset _ _
  have deg : ∀ y ∈ L, (J.filter fun x => E x y).card ≤ m^2 := by
    intro y hy
    have hn := mem_sdiff.mp hy
    have hh : ¬m^2 ≤ (A.filter fun x => E x y).card :=
      fun h => hn.2 (mem_filter.mpr ⟨hn.1,h⟩)
    exact (card_le_card (filter_subset_filter _ hj)).trans (lt_of_not_ge hh).le
  have edges := incidence J L E (a := m^3) (fun _ h => (mem_filter.mp h).2) deg
  rw [show m^3 = m*m^2 by ring, ← Nat.mul_assoc] at edges
  have size := Nat.le_of_mul_le_mul_right edges (Nat.pow_pos hm)
  obtain ⟨S,T,hs,ht,cost,hit⟩ := greedy A H E m hm (fun _ h => (mem_filter.mp h).2)
  refine ⟨S ∪ J,T,union_subset hs hj,ht.trans sub,?_,?_⟩
  · have inc := Nat.mul_le_mul_right m (card_union_le S J)
    rw [Nat.add_mul] at inc cost ⊢
    have total := card_sdiff_add_card_eq_card sub
    change L.card + H.card = B.card at total
    omega
  intro x hx
  by_cases xj : x ∈ J
  · have none : (B.filter fun y => E x y ∧ y ∉ T ∧ ¬∃ z ∈ S ∪ J, E z y) = ∅ := by
      apply not_nonempty_iff_eq_empty.mp
      rintro ⟨y,hy⟩
      obtain ⟨_,edge,_,no⟩ := mem_filter.mp hy
      exact no ⟨x,mem_union_right _ xj,edge⟩
    rw [none, card_empty]
    exact Nat.pow_pos hm
  have few : (L.filter (E x)).card < m^3 := lt_of_not_ge fun h => xj (mem_filter.mpr ⟨hx,h⟩)
  refine lt_of_le_of_lt (card_le_card ?_) few
  intro y hy
  obtain ⟨byy,edge,yt,no⟩ := mem_filter.mp hy
  refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨byy,fun yh => ?_⟩,edge⟩
  obtain ⟨z,hz,ez⟩ := (hit y yh).resolve_left yt
  exact no ⟨z,mem_union_left _ hz,ez⟩

#print axioms cover
end RareTransition
