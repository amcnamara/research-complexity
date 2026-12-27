import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A table is represented by its support. The only affine property needed here
is that a collision gives a symmetric difference with the image of zero. -/

namespace ListsReview

open Finset
variable {I J C : Type} [DecidableEq I] [DecidableEq C]

def Difference (f : Finset I → C) : Prop :=
  ∀ A B, f A = f B → f ((A \ B) ∪ (B \ A)) = f ∅

/-- On positions the suffix misses, every change preserving the record of
zero must be accepted. Pair each input with the representative of its record
and charge its symmetric difference to the accepted zero fiber. -/
theorem missed_bound (f : Finset I → C) (hf : Difference f)
    (Y : Finset (Finset I)) (U : Finset I)
    (accept : ∀ D ⊆ U, f D = f ∅ → D ∈ Y) :
    2 ^ U.card ≤ (U.powerset.image f).card * (Y.filter fun D => f D = f ∅).card := by
  classical
  let rep := fun c : C =>
    if h : ∃ D ∈ U.powerset, f D = c then h.choose else ∅
  have spec (A : Finset I) (ha : A ∈ U.powerset) :
      rep (f A) ⊆ U ∧ f (rep (f A)) = f A := by
    have h : ∃ D ∈ U.powerset, f D = f A := ⟨A, ha, rfl⟩
    unfold rep
    rw [dif_pos h]
    exact ⟨mem_powerset.mp h.choose_spec.1, h.choose_spec.2⟩
  rw [← card_powerset, ← card_product]
  apply card_le_card_of_injOn (fun A => (f A, (A \ rep (f A)) ∪ (rep (f A) \ A)))
  · intro A ha
    obtain ⟨hr, eq⟩ := spec A ha
    have z := hf _ _ eq.symm
    exact mem_product.mpr ⟨mem_image_of_mem f ha, mem_filter.mpr
      ⟨accept _ (union_subset (sdiff_subset.trans (mem_powerset.mp ha))
        (sdiff_subset.trans hr)) z, z⟩⟩
  · intro A _ B _ eq
    obtain ⟨e, h⟩ := Prod.mk.inj eq
    rw [e] at h
    ext x
    have mem := Finset.ext_iff.mp h x
    by_cases hx : x ∈ rep (f B)
    · apply not_iff_not.mp
      simpa [hx] using mem
    · simpa [hx] using mem

omit [DecidableEq I] in
/-- Gate identifiers are topological natural numbers. The trace is the set
of gates with output one. A gate outside the cut is determined, on this
subcube, by earlier outputs. Taps are fixed on the subcube. -/
theorem cut_image (f : Finset I → C) (S : Finset I)
    (trace : Finset I → Finset ℕ) (cut : Finset ℕ)
    (step : ∀ A ⊆ S, ∀ B ⊆ S, ∀ i ∉ cut,
      (∀ j < i, j ∈ trace A ↔ j ∈ trace B) → (i ∈ trace A ↔ i ∈ trace B))
    (out : ∀ A ⊆ S, ∀ B ⊆ S, trace A = trace B → f A = f B) :
    (S.powerset.image f).card ≤ 2 ^ cut.card := by
  classical
  let rep := fun c : C =>
    if h : ∃ D ∈ S.powerset, f D = c then h.choose else ∅
  have spec (c : C) (hc : c ∈ S.powerset.image f) :
      rep c ⊆ S ∧ f (rep c) = c := by
    have h := mem_image.mp hc
    unfold rep
    rw [dif_pos h]
    exact ⟨mem_powerset.mp h.choose_spec.1, h.choose_spec.2⟩
  rw [← card_powerset]
  apply card_le_card_of_injOn (fun c => trace (rep c) ∩ cut)
  · exact fun _ _ => mem_powerset.mpr inter_subset_right
  · intro c hc d hd eq
    obtain ⟨ha, ca⟩ := spec c hc
    obtain ⟨hb, db⟩ := spec d hd
    refine ca.symm.trans ((out _ ha _ hb ?_).trans db)
    ext i
    induction i using Nat.strongRecOn with
    | ind i ih =>
      by_cases hi : i ∈ cut
      · simpa [hi] using Finset.ext_iff.mp eq i
      · exact step _ ha _ hb i hi ih

theorem nonempty_change (f : Finset I → C) (hf : Difference f)
    (S : Finset I) (drop : (S.powerset.image f).card < 2 ^ S.card) :
    ∃ D ⊆ S, D.Nonempty ∧ f D = f ∅ := by
  rw [← card_powerset] at drop
  obtain ⟨A, hA, B, hB, ne, eq⟩ :=
    exists_ne_map_eq_of_card_lt_of_maps_to drop (f := f)
      (fun x hx => mem_image_of_mem f hx)
  refine ⟨_, union_subset (sdiff_subset.trans (mem_powerset.mp hA))
    (sdiff_subset.trans (mem_powerset.mp hB)), ?_, hf A B eq⟩
  apply nonempty_iff_ne_empty.mpr
  intro empty
  rw [union_eq_empty, sdiff_eq_empty_iff_subset, sdiff_eq_empty_iff_subset] at empty
  exact ne (Subset.antisymm empty.1 empty.2)

theorem count_fiber (f : Finset I → C) (hf : Difference f)
    (Y : Finset (Finset I)) (blocks : J → Finset I) (pool : Finset J) (k r : ℕ)
    (thin : ∀ j, (blocks j).card ≤ r)
    (apart : ∀ i j, i ≠ j → Disjoint (blocks i) (blocks j))
    (drop : ∀ j, ((blocks j).powerset.image f).card < 2 ^ (blocks j).card)
    (cheap : ∀ s : Finset I, s.card ≤ k * r → s ∈ Y) :
    pool.card.choose k ≤ (Y.filter fun s => f s = f ∅).card := by
  classical
  choose D inside pos zero using fun i => nonempty_change f hf (blocks i) (drop i)
  have disj (i j) (hne : i ≠ j) : Disjoint (D i) (D j) :=
    (apart i j hne).mono (inside i) (inside j)
  have same (t : Finset J) : f (t.biUnion D) = f ∅ := by
    induction t using Finset.induction_on with
    | empty => simp
    | @insert i t fresh ih =>
      have d : Disjoint (D i) (t.biUnion D) :=
        (disjoint_biUnion_right _ _ _).mpr fun j hj =>
          disj i j (fun h => fresh (h.symm ▸ hj))
      have h := hf _ _ ((zero i).trans ih.symm)
      rw [Finset.sdiff_eq_self_of_disjoint d,
        Finset.sdiff_eq_self_of_disjoint d.symm] at h
      rw [biUnion_insert]
      exact h
  have recover (s t : Finset J) (e : s.biUnion D = t.biUnion D) : s ⊆ t := by
    intro i hi
    obtain ⟨x, hx⟩ := pos i
    have h : x ∈ s.biUnion D := mem_biUnion.mpr ⟨i, hi, hx⟩
    rw [e] at h
    obtain ⟨j, hj, hx'⟩ := mem_biUnion.mp h
    have eq : i = j := by
      by_contra ne
      exact Finset.disjoint_left.mp (disj i j ne) hx hx'
    exact eq.symm ▸ hj
  rw [← card_powersetCard]
  apply card_le_card_of_injOn (fun s => s.biUnion D)
  · intro s hs
    have bound := card_biUnion_le_card_mul s D r
      (fun i _ => (card_le_card (inside i)).trans (thin i))
    rw [(mem_powersetCard.mp hs).2] at bound
    exact mem_filter.mpr ⟨cheap _ bound, same s⟩
  · intro s _ t _ eq
    exact Subset.antisymm (recover s t eq) (recover t s eq.symm)

#print axioms missed_bound
#print axioms cut_image
#print axioms nonempty_change
#print axioms count_fiber

end ListsReview
