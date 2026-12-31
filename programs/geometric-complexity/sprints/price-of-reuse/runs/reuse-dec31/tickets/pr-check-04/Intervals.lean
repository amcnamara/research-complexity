import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.Filter
open Finset

/-! One sibling order. A hull (l,r) uses exactly the order gaps i
with l ≤ i < r. In particular, intervals can touch without meeting. -/
namespace HullCheck

abbrev Hull := ℕ × ℕ

def Apart (x y : Hull) : Prop := x.2 ≤ y.1 ∨ y.2 ≤ x.1

/-- After taking the earliest right endpoint, at most one hull in any
disjoint list is lost. Equal right endpoints pose no problem. -/
theorem remaining (F : Finset Hull) (r : ℕ)
    (first : ∀ x ∈ F, r ≤ x.2)
    (own : ∀ x ∈ F, ∀ y ∈ F, x ≠ y → Apart x y) :
    F.card ≤ (F.filter (fun x => r ≤ x.1)).card + 1 := by
  have atMost : (F.filter (fun x => ¬ r ≤ x.1)).card ≤ 1 := by
    apply card_le_one.mpr
    intro x hx y hy
    obtain ⟨hx, h⟩ := mem_filter.mp hx
    obtain ⟨hy, g⟩ := mem_filter.mp hy
    by_contra hn
    rcases own x hx y hy hn with p|p
    · exact g ((first x hx).trans p)
    · exact h ((first y hy).trans p)
  have eq := filter_card_add_filter_neg_card_eq_card (s := F) (fun x => r ≤ x.1)
  omega

/-- Give each marked recipient one hull of its own using a common set of
disjoint intervals. The number of lists and their lengths can vary. -/
theorem simultaneous {α : Type*} (P : Finset α) (F : α → Finset Hull)
    (enough : ∀ i ∈ P, P.card ≤ (F i).card)
    (own : ∀ i ∈ P, ∀ x ∈ F i, ∀ y ∈ F i, x ≠ y → Apart x y) :
    ∃ f : α → Hull, (∀ i ∈ P, f i ∈ F i) ∧
      ∀ i ∈ P, ∀ j ∈ P, i ≠ j → Apart (f i) (f j) := by
  classical
  induction P using Finset.strongInductionOn generalizing F with
  | _ P ih =>
    by_cases ne : P.Nonempty
    · have someHull : (P.biUnion F).Nonempty := by
        obtain ⟨i, hi⟩ := ne
        obtain ⟨x, hx⟩ := card_pos.mp ((card_pos.mpr ⟨i, hi⟩).trans_le (enough i hi))
        exact ⟨x, mem_biUnion.mpr ⟨i, hi, hx⟩⟩
      obtain ⟨x, hx, top⟩ := exists_min_image (P.biUnion F) Prod.snd someHull
      obtain ⟨i, hi, member⟩ := mem_biUnion.mp hx
      let G := fun j => (F j).filter fun y => x.2 ≤ y.1
      have size (j) (hj : j ∈ P.erase i) : (P.erase i).card ≤ (G j).card := by
        have p := (mem_erase.mp hj).2
        have a := enough j p
        have b : (F j).card ≤ (G j).card + 1 := remaining (F j) x.2
          (fun y hy => top y (mem_biUnion.mpr ⟨j, p, hy⟩)) (own j p)
        have c := card_erase_add_one hi
        omega
      obtain ⟨g, pick, dis⟩ := ih (P.erase i) (erase_ssubset hi) G size
        (fun j hj y hy z hz => own j (mem_erase.mp hj).2 y
          (mem_filter.mp hy).1 z (mem_filter.mp hz).1)
      refine ⟨fun j => if j = i then x else g j, ?_, ?_⟩
      · intro j hj
        dsimp only
        by_cases e : j = i
        · subst j
          simpa using member
        · rw [if_neg e]
          exact (mem_filter.mp (pick j (mem_erase.mpr ⟨e, hj⟩))).1
      · intro j hj k hk hne
        dsimp only
        by_cases ej : j = i
        · subst j
          rw [if_pos rfl, if_neg hne.symm]
          exact Or.inl (mem_filter.mp (pick k (mem_erase.mpr ⟨hne.symm, hk⟩))).2
        by_cases ek : k = i
        · subst k
          rw [if_neg ej, if_pos rfl]
          exact Or.inr (mem_filter.mp (pick j (mem_erase.mpr ⟨ej, hj⟩))).2
        rw [if_neg ej, if_neg ek]
        exact dis j (mem_erase.mpr ⟨ej, hj⟩) k (mem_erase.mpr ⟨ek, hk⟩) hne
    · rw [not_nonempty_iff_eq_empty.mp ne]
      exact ⟨fun _ => (0, 0), by simp⟩

/-- A family that has no long disjoint list can be cut by few order gaps.
The witness on the right is itself a disjoint subfamily. -/
theorem cut (F : Finset Hull) (valid : ∀ x ∈ F, x.1 < x.2) :
    ∃ G ⊆ F, ∃ C : Finset ℕ, C.card ≤ G.card ∧
      (∀ y ∈ G, ∀ z ∈ G, y ≠ z → Apart y z) ∧
      ∀ y ∈ F, ∃ c ∈ C, y.1 ≤ c ∧ c < y.2 := by
  induction F using Finset.strongInductionOn with
  | _ F ih =>
    by_cases ne : F.Nonempty
    · obtain ⟨x, hx, top⟩ := exists_min_image F Prod.snd ne
      let H := F.filter fun y => x.2 ≤ y.1
      have sub : H ⊆ F := filter_subset _ _
      have leave : x ∉ H := fun h => (not_le.mpr (valid x hx)) (mem_filter.mp h).2
      have ltH : H ⊂ F := ⟨sub, fun h => leave (h hx)⟩
      obtain ⟨G, sg, C, bound, dis, stab⟩ := ih H ltH (fun y hy => valid y (sub hy))
      have nx : x ∉ G := fun h => leave (sg h)
      have right (y) (h : y ∈ G) : x.2 ≤ y.1 := (mem_filter.mp (sg h)).2
      refine ⟨insert x G, insert_subset hx (sg.trans sub), insert (x.2 - 1) C, ?_, ?_, ?_⟩
      · rw [card_insert_of_not_mem nx]
        exact (card_insert_le _ _).trans (Nat.succ_le_succ bound)
      · intro y hy z hz hn
        rcases mem_insert.mp hy with rfl|h
        · exact Or.inl (right z (mem_of_mem_insert_of_ne hz hn.symm))
        rcases mem_insert.mp hz with rfl|g
        · exact Or.inr (right y h)
        exact dis y h z g hn
      · intro y hy
        by_cases good : x.2 ≤ y.1
        · obtain ⟨c, hc, ok⟩ := stab y (mem_filter.mpr ⟨hy, good⟩)
          exact ⟨c, mem_insert_of_mem hc, ok⟩
        · have h := top y hy
          exact ⟨x.2-1, mem_insert_self _ _, by omega⟩
    · rw [not_nonempty_iff_eq_empty.mp ne]
      exact ⟨∅, by simp, ∅, by simp⟩

#print axioms cut
#print axioms remaining
#print axioms simultaneous
end HullCheck
