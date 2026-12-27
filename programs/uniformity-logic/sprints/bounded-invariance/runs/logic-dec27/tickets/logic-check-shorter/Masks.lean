import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card

/-!
The masks are finite sets of obligations. Every exceptional point occurs
once, even if it was described by many slots. Permitted bits can already
include an additional restriction at any specified point.
-/
namespace Incidences
open Finset

variable {C : Type} {u : ℕ}
variable (bits : C → Finset Bool) (pays : C → Bool → Finset (Fin u))

def masks : List C → Finset (Finset (Fin u))
  | [] => {∅}
  | c :: tail =>
    (masks tail).biUnion fun old => (bits c).image fun b => old ∪ pays c b

theorem size (cs : List C) : #(masks bits pays cs) ≤ 2^u := by
  have sub : masks bits pays cs ⊆ (univ : Finset (Fin u)).powerset :=
    fun _ _ => mem_powerset.mpr (subset_univ _)
  simpa only [card_powerset, card_fin] using card_le_card sub

def usable (cs : List C) (row : C → Bool) (need : Finset (Fin u)) :=
  (∀ c ∈ cs, row c ∈ bits c) ∧ ∀ i ∈ need, ∃ c ∈ cs, i ∈ pays c (row c)

-- Direct comparison with an entire function, rather than a sequence of
-- unrelated choices at the syntactic names of a column.
theorem realizes (cs : List C) (unique : cs.Nodup) (need : Finset (Fin u)) :
    (∃ m ∈ masks bits pays cs, need ⊆ m) ↔ ∃ row, usable bits pays cs row need := by
  classical
  induction cs generalizing need with
  | nil =>
    simp only [masks, mem_singleton, usable, List.not_mem_nil]
    constructor
    · rintro ⟨_, rfl, h⟩
      exact ⟨fun _ => false, fun _ hc => hc.elim, fun i hi => by have h0 := h hi; simp at h0⟩
    · rintro ⟨_, _, h⟩
      exact ⟨∅, rfl, fun i hi => by obtain ⟨_, bad, _⟩ := h i hi; exact bad.elim⟩
  | cons c cs ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp unique
    constructor
    · rintro ⟨m, hm, incl⟩
      rw [masks, mem_biUnion] at hm
      obtain ⟨old, prev, edge⟩ := hm
      obtain ⟨b, ok, rfl⟩ := mem_image.mp edge
      have paid : need \ pays c b ⊆ old := by
        intro i hi
        obtain ⟨due, miss⟩ := mem_sdiff.mp hi
        exact (mem_union.mp (incl due)).resolve_right miss
      obtain ⟨r, valid, gives⟩ := (ih rest _).mp ⟨old, prev, paid⟩
      let row := fun d => if d = c then b else r d
      have same (d : C) (hd : d ∈ cs) : row d = r d := by
        exact if_neg (fun h : d = c => fresh (h ▸ hd))
      refine ⟨row, ?_, ?_⟩
      · intro d hd
        rcases List.mem_cons.mp hd with rfl | ht
        · simpa [row] using ok
        · rw [same d ht]
          exact valid d ht
      · intro i due
        by_cases hit : i ∈ pays c b
        · exact ⟨c, List.mem_cons_self, by simpa [row] using hit⟩
        obtain ⟨d, hd, cover⟩ := gives i (mem_sdiff.mpr ⟨due, hit⟩)
        exact ⟨d, List.mem_cons_of_mem _ hd, by rw [same d hd]; exact cover⟩
    · rintro ⟨r, valid, gives⟩
      have h : usable bits pays cs r (need \ pays c (r c)) := by
        refine ⟨fun d hd => valid d (List.mem_cons_of_mem _ hd), ?_⟩
        intro i hi
        obtain ⟨due, miss⟩ := mem_sdiff.mp hi
        obtain ⟨d, hd, cover⟩ := gives i due
        rcases List.mem_cons.mp hd with rfl | ht
        · exact (miss cover).elim
        exact ⟨d, ht, cover⟩
      obtain ⟨old, mem, paid⟩ := (ih rest _).mpr ⟨r, h⟩
      refine ⟨old ∪ pays c (r c), ?_, ?_⟩
      · rw [masks]
        exact mem_biUnion.mpr ⟨old, mem,
          mem_image.mpr ⟨_, valid c List.mem_cons_self, rfl⟩⟩
      · intro i due
        by_cases hit : i ∈ pays c (r c)
        · exact mem_union.mpr (.inr hit)
        exact mem_union.mpr (.inl (paid (mem_sdiff.mpr ⟨due, hit⟩)))

#print axioms size
#print axioms realizes
end Incidences
