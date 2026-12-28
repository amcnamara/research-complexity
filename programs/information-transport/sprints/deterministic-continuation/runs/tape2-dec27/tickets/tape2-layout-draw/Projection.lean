import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Vandermonde

namespace DrawProjection

open Finset
variable {I : Type} [DecidableEq I]

/-- One small fiber per prospective projection can be deleted before using
    the shattering lemma. With loss budget m per pattern, every label has more than m representatives. -/
theorem rich [Fintype I] (A : Finset (Finset I)) (d m : ℕ)
    (room : (∑ k ∈ range d, (Fintype.card I).choose k) +
      (Fintype.card I).choose d * m < A.card) :
    ∃ s : Finset I, s.card = d ∧ ∀ t ⊆ s, m < #{x ∈ A | s ∩ x = t} := by
  classical
  let ss := (univ : Finset I).powersetCard d
  let lost := fun s t : Finset I => A.filter fun x => s ∩ x = t
  by_contra! no
  have pick : ∀ s : Finset I, ∃ t, s ∈ ss → t ⊆ s ∧ (lost s t).card ≤ m := by
    intro s
    by_cases hs : s ∈ ss
    · obtain ⟨t, ht, h⟩ := no s (mem_powersetCard.mp hs).2
      exact ⟨t, fun _ => ⟨ht, h⟩⟩
    · exact ⟨∅, fun h => False.elim (hs h)⟩
  choose pat hpat using pick
  let E := ss.biUnion fun s => lost s (pat s)
  have loss : E.card ≤ (Fintype.card I).choose d * m := by
    refine card_biUnion_le.trans ?_
    calc
      _ ≤ ∑ _s ∈ ss, m := sum_le_sum fun s hs => (hpat s hs).2
      _ = _ := by simp [ss, card_powersetCard]
  let B := A \ E
  have small : ∀ v ∈ B.shatterer, v.card < d := by
    intro v hv
    by_contra! big
    obtain ⟨s, sub, eq⟩ := exists_subset_card_eq big
    have hs : s ∈ ss := mem_powersetCard.mpr ⟨subset_univ _, eq⟩
    obtain ⟨x, hx, hit⟩ := ((mem_shatterer.mp hv).mono_right sub) (hpat s hs).1
    have hx' := mem_sdiff.mp hx
    exact hx'.2 (mem_biUnion.mpr ⟨s, hs, mem_filter.mpr ⟨hx'.1, hit⟩⟩)
  have bound : B.card ≤ ∑ k ∈ range d, (Fintype.card I).choose k := by
    have cover : B.shatterer ⊆ (range d).biUnion
        (fun k => (univ : Finset I).powersetCard k) := by
      intro v hv
      exact mem_biUnion.mpr ⟨v.card, mem_range.mpr (small v hv),
        mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
    refine B.card_le_card_shatterer.trans ((card_le_card cover).trans ?_)
    simpa only [card_powersetCard, card_univ] using
      (card_biUnion_le (s := range d) (t := fun k => (univ : Finset I).powersetCard k))
  have cov : A ⊆ B ∪ E := by
    intro x hx
    by_cases h : x ∈ E
    · exact mem_union_right _ h
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hx, h⟩)
  exact (Nat.not_le_of_lt room) ((card_le_card cov).trans
    ((card_union_le B E).trans (Nat.add_le_add bound loss)))

/-- On the chosen cube, either half determines the word. Given a pair
    from the intersection, splice opposite halves, resetting seam blocks
    to get an element of the product. Store one mixed bit per seam cell. -/
theorem square (hits box : Finset (I → Bool)) (left seam : Finset I)
    (ld : ∀ x ∈ hits, ∀ y ∈ hits, (∀ j ∈ left, x j = y j) → x = y)
    (rd : ∀ x ∈ hits, ∀ y ∈ hits, (∀ j ∉ left, x j = y j) → x = y)
    (reset : I → Bool)
    (ok : ∀ x ∈ hits, ∀ y ∈ hits, (fun j => if j ∈ seam then reset j
      else if j ∈ left then x j else y j) ∈ box) :
    hits.card ^ 2 ≤ box.card * 2 ^ seam.card := by
  classical
  let mix := fun p : ↥hits × ↥hits => fun j =>
    if j ∈ left then p.1.val j else p.2.val j
  let enc : (↥hits × ↥hits) → ↥box × (↥seam → Bool) := fun p =>
    (⟨fun j => if j ∈ seam then reset j else mix p j,
      ok _ p.1.property _ p.2.property⟩, fun j => mix p j.val)
  have inj : Function.Injective enc := by
    intro p q eq
    have allj : ∀ j, mix p j = mix q j := by
      intro j
      by_cases h : j ∈ seam
      · exact congrArg (fun v => v.2 ⟨j,h⟩) eq
      · simpa only [enc, if_neg h] using congrArg (fun v => v.1.val j) eq
    apply Prod.ext
    · apply Subtype.ext
      exact ld _ p.1.property _ q.1.property fun j h => by simpa [mix, h] using allj j
    · apply Subtype.ext
      exact rd _ p.2.property _ q.2.property fun j h => by simpa [mix, h] using allj j
  simpa only [Fintype.card_prod, Fintype.card_coe, Fintype.card_fun, Fintype.card_bool,
    pow_two] using Fintype.card_le_of_injective enc inj

#print axioms rich
#print axioms square
end DrawProjection
