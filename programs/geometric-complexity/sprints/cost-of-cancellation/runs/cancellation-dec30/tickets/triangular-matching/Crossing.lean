import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Powerset

/- P x is the set of negative slots marked at x and Q x is the set
   of strict row slots there. The disjointness hypothesis is pointwise. -/
namespace MatchingCrossing

open Finset

variable {α ι : Type*} [Fintype ι] [DecidableEq ι]
variable (P Q : α → Finset ι)

def patterns (X : Finset α) : Finset (Finset ι) :=
  univ.filter fun K => (∃ x ∈ X, K ⊆ P x) ∧ (∃ y ∈ X, K ⊆ Q y)

theorem occurs {X : Finset α} {K : Finset ι} :
    K ∈ patterns P Q X ↔ (∃ x ∈ X, K ⊆ P x) ∧ (∃ y ∈ X, K ⊆ Q y) := by
  simp [patterns]

theorem restrictPatterns {X Y : Finset α} (sub : Y ⊆ X) :
    patterns P Q Y ⊆ patterns P Q X := by
  intro K h
  obtain ⟨⟨x, hx, hxp⟩, ⟨y, hy, hyq⟩⟩ := (occurs P Q).mp h
  exact (occurs P Q).mpr ⟨⟨x, sub hx, hxp⟩, ⟨y, sub hy, hyq⟩⟩

theorem halving (X : Finset α) (i : ι) (h : ∀ x ∈ X, Disjoint (P x) (Q x)) :
    (patterns P Q (X.filter fun x => i ∈ P x)).card +
    (patterns P Q (X.filter fun x => i ∈ Q x)).card ≤ (patterns P Q X).card := by
  let L := patterns P Q (X.filter fun x => i ∈ P x)
  let R := patterns P Q (X.filter fun x => i ∈ Q x)
  let add := fun K : Finset ι => insert i K
  have drop : ∀ K ∈ L ∪ R, i ∉ K := by
    intro K hK hi
    rcases mem_union.mp hK with hL | hR
    · obtain ⟨_, ⟨y, hy, hky⟩⟩ := (occurs P Q).mp hL
      obtain ⟨hyX, hyP⟩ := mem_filter.mp hy
      exact disjoint_left.mp (h y hyX) hyP (hky hi)
    · obtain ⟨⟨x, hx, hkx⟩, _⟩ := (occurs P Q).mp hR
      obtain ⟨hxX, hxQ⟩ := mem_filter.mp hx
      exact disjoint_left.mp (h x hxX) (hkx hi) hxQ
  have sub : (L ∪ R) ∪ (L ∩ R).image add ⊆ patterns P Q X := by
    intro K hK
    rcases mem_union.mp hK with h₁ | h₂
    · rcases mem_union.mp h₁ with hL | hR
      · exact restrictPatterns P Q (filter_subset _ _) hL
      · exact restrictPatterns P Q (filter_subset _ _) hR
    obtain ⟨S, hS, rfl⟩ := mem_image.mp h₂
    obtain ⟨hL, hR⟩ := mem_inter.mp hS
    obtain ⟨⟨x, hx, hxs⟩, _⟩ := (occurs P Q).mp hL
    obtain ⟨_, ⟨y, hy, hys⟩⟩ := (occurs P Q).mp hR
    obtain ⟨hxX, hxP⟩ := mem_filter.mp hx
    obtain ⟨hyX, hyQ⟩ := mem_filter.mp hy
    exact (occurs P Q).mpr
      ⟨⟨x, hxX, insert_subset hxP hxs⟩, ⟨y, hyX, insert_subset hyQ hys⟩⟩
  have disj : Disjoint (L ∪ R) ((L ∩ R).image add) := by
    apply disjoint_left.mpr
    intro K hK h'
    obtain ⟨S, _, rfl⟩ := mem_image.mp h'
    exact drop _ hK (mem_insert_self _ _)
  have inj : Set.InjOn add (L ∩ R : Finset (Finset ι)) := by
    intro K hK S hS eq
    have hk := drop K (mem_union.mpr (Or.inl (mem_inter.mp hK).1))
    have hs := drop S (mem_union.mpr (Or.inl (mem_inter.mp hS).1))
    have b := congrArg (fun U : Finset ι => U.erase i) eq
    simpa only [add, erase_insert hk, erase_insert hs] using b
  have b := card_le_card sub
  rw [card_union_of_disjoint disj, card_image_iff.mpr inj, card_union_add_card_inter] at b
  exact b

#print axioms MatchingCrossing.halving

end MatchingCrossing
