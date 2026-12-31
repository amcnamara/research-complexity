import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset

/-! Verification of the old-recipient allocation. An edge remembers its
orientation, but both ends draw from the same set of masks. -/
namespace ReuseMatching
open Finset
variable {Mask : Type*} [DecidableEq Mask]

def touches (e : Mask × Mask) (x : Mask) : Prop := x = e.1 ∨ x = e.2

def separated (M : Finset (Mask × Mask)) : Prop :=
  ∀ e ∈ M, ∀ f ∈ M, ∀ x, touches e x → touches f x → e = f

def ends (M : Finset (Mask × Mask)) : Finset Mask :=
  M.image Prod.fst ∪ M.image Prod.snd

theorem ends_card (M : Finset (Mask × Mask)) : (ends M).card ≤ 2*M.card := by
  rw [Nat.two_mul]
  exact (card_union_le _ _).trans (Nat.add_le_add card_image_le card_image_le)

theorem incident {M : Finset (Mask × Mask)} {x : Mask} :
    x ∈ ends M ↔ ∃ e ∈ M, touches e x := by
  constructor
  · intro h
    rcases mem_union.mp h with h|h
    · obtain ⟨e, he, rfl⟩ := mem_image.mp h
      exact ⟨e, he, Or.inl rfl⟩
    · obtain ⟨e, he, rfl⟩ := mem_image.mp h
      exact ⟨e, he, Or.inr rfl⟩
  · rintro ⟨e, he, hx⟩
    rcases hx with rfl|rfl
    · exact mem_union.mpr (Or.inl (mem_image_of_mem _ he))
    · exact mem_union.mpr (Or.inr (mem_image_of_mem _ he))

/-- The cover is chosen from the graph before testing the designated edge. -/
theorem matching_or_cover (E : Finset (Mask × Mask)) (G : ℕ) :
    (∃ M ⊆ E, separated M ∧ G ≤ M.card) ∨
    (∃ C : Finset Mask, C.card < 2*G ∧ ∀ e ∈ E, e.1 ∈ C ∨ e.2 ∈ C) := by
  classical
  let choices := E.powerset.filter separated
  have nonempty : choices.Nonempty :=
    ⟨∅, mem_filter.mpr ⟨empty_mem_powerset _, by simp [separated]⟩⟩
  obtain ⟨M, hM, hmax⟩ := exists_max_image choices Finset.card nonempty
  obtain ⟨hm, hs⟩ := mem_filter.mp hM
  have sub := mem_powerset.mp hm
  by_cases big : G ≤ M.card
  · exact Or.inl ⟨M, sub, hs, big⟩
  right
  refine ⟨ends M, (ends_card M).trans_lt (by omega), ?_⟩
  intro e he
  by_contra outside
  have avoid : ∀ x, touches e x → x ∈ ends M → False := by
    rintro x (rfl|rfl) hx
    · exact outside (.inl hx)
    · exact outside (.inr hx)
  have fresh : e ∉ M := fun h =>
    avoid _ (.inl rfl) (incident.mpr ⟨e, h, .inl rfl⟩)
  have larger : insert e M ∈ choices := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset he sub), ?_⟩
    intro a ha b hb x hax hbx
    rcases mem_insert.mp ha with rfl|hA <;> rcases mem_insert.mp hb with rfl|hB
    · rfl
    · exact (avoid x hax (incident.mpr ⟨_, hB, hbx⟩)).elim
    · exact (avoid x hbx (incident.mpr ⟨_, hA, hax⟩)).elim
    · exact hs a hA b hB x hax hbx
  have := hmax _ larger
  rw [card_insert_of_not_mem fresh] at this
  omega

/-- Each forbidden mask eliminates at most one edge of this matching. -/
theorem reserve (M : Finset (Mask × Mask)) (used : Finset Mask) (q : ℕ)
    (hs : separated M) (space : used.card + q ≤ M.card) :
    ∃ R ⊆ M, R.card = q ∧ Disjoint (ends R) used := by
  let bad := M.filter fun e => e.1 ∈ used ∨ e.2 ∈ used
  let pick := fun e : Mask × Mask => if e.1 ∈ used then e.1 else e.2
  have hits (e) : touches e (pick e) := by
    unfold pick touches
    split
    · exact .inl rfl
    · exact .inr rfl
  have loss : bad.card ≤ used.card := by
    apply card_le_card_of_injOn pick
    · intro e he
      unfold pick
      split
      · assumption
      · exact (mem_filter.mp he).2.resolve_left (by assumption)
    · intro e he f hf heq
      exact hs e (mem_filter.mp he).1 f (mem_filter.mp hf).1 _ (hits e) (heq.symm ▸ hits f)
  have room : q ≤ (M \ bad).card := by
    have := le_card_sdiff bad M
    omega
  obtain ⟨R, incl, size⟩ := exists_subset_card_eq room
  refine ⟨R, fun _ he => (mem_sdiff.mp (incl he)).1, size, disjoint_left.mpr ?_⟩
  intro x hx hu
  obtain ⟨e, he, hit⟩ := incident.mp hx
  obtain ⟨hem, clean⟩ := mem_sdiff.mp (incl he)
  apply clean
  refine mem_filter.mpr ⟨hem, ?_⟩
  rcases hit with rfl|rfl
  · exact .inl hu
  · exact .inr hu

/-- Choose all old recipients' pairs in one order. The initial used set
contains the designated pair and the pairs for the new positions. -/
theorem joint {I : Type*} (S : Finset I) (E : I → Finset (Mask × Mask))
    (used : Finset Mask) (q G : ℕ)
    (enough : used.card + 2*S.card*q ≤ G)
    (large : ∀ i ∈ S, ∃ M ⊆ E i, separated M ∧ G ≤ M.card) :
    ∃ R : I → Finset (Mask × Mask),
      (∀ i ∈ S, R i ⊆ E i ∧ separated (R i) ∧ (R i).card = q ∧
        Disjoint (ends (R i)) used) ∧
      ∀ i ∈ S, ∀ j ∈ S, i ≠ j → Disjoint (ends (R i)) (ends (R j)) := by
  classical
  induction S using Finset.induction_on generalizing used with
  | empty => exact ⟨fun _ => ∅, by simp⟩
  | @insert i S fresh ih =>
    obtain ⟨M, sub, sep, size⟩ := large i (mem_insert_self _ _)
    rw [card_insert_of_not_mem fresh, Nat.mul_add, Nat.add_mul,
      Nat.mul_one] at enough
    obtain ⟨R, incl, count, clear⟩ := reserve M used q sep (by omega)
    have remaining : (used ∪ ends R).card + 2*S.card*q ≤ G := by
      have := card_union_le used (ends R)
      have := ends_card R
      omega
    obtain ⟨T, ok, apart⟩ := ih (used ∪ ends R) remaining
      (fun j hj => large j (mem_insert_of_mem hj))
    let choice := fun j => if j = i then R else T j
    have old (j) (hj : j ∈ S) : choice j = T j :=
      if_neg (by rintro rfl; exact fresh hj)
    have new : choice i = R := if_pos rfl
    have clean (j) (hj : j ∈ S) :
        Disjoint (ends (T j)) used ∧ Disjoint (ends (T j)) (ends R) :=
      disjoint_union_right.mp (ok j hj).2.2.2
    refine ⟨choice, ?_, ?_⟩
    · intro j hj
      rcases mem_insert.mp hj with eq|mem
      · rw [eq, new]
        exact ⟨fun _ he => sub (incl he),
          fun a ha b hb => sep a (incl ha) b (incl hb), count, clear⟩
      · rw [old j mem]
        exact ⟨(ok j mem).1, (ok j mem).2.1, (ok j mem).2.2.1, (clean j mem).1⟩
    · intro j hj l hl ne
      rcases mem_insert.mp hj with a|a <;> rcases mem_insert.mp hl with b|b
      · exact (ne (a.trans b.symm)).elim
      · rw [a, new, old l b]
        exact (clean l b).2.symm
      · rw [b, new, old j a]
        exact (clean j a).2
      · rw [old j a, old l b]
        exact apart j a l b ne

#print axioms matching_or_cover
#print axioms reserve
#print axioms joint
end ReuseMatching
