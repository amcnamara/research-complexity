import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace PositivePairs
open Finset

-- A support is given. All maps, pools and rows are fixed independently.
def bucket (S : Finset ℕ) (g : ℕ → ℕ) (b : ℕ) := S.filter (fun i => g i = b)
def colliders (S : Finset ℕ) (g : ℕ → ℕ) :=
  S.filter (fun i => 1 < (bucket S g (g i)).card)
def repeats (S : Finset ℕ) (g : ℕ → ℕ) :=
  ∑ b ∈ S.image g, ((bucket S g b).card - 1)

theorem pair_row (S P : Finset ℕ) (g : ℕ → ℕ) :
    (P ∩ colliders S g).Nonempty ↔
    ∃ i ∈ P, i ∈ S ∧ ∃ j ∈ S, j ≠ i ∧ g j = g i := by
  constructor
  · rintro ⟨i, hi⟩
    obtain ⟨ip, ic⟩ := mem_inter.mp hi
    obtain ⟨is, size⟩ := mem_filter.mp ic
    obtain ⟨j, hj, ne⟩ := exists_ne_of_one_lt_card size i
    obtain ⟨js, eq⟩ := mem_filter.mp hj
    exact ⟨i, ip, is, j, js, ne, eq⟩
  · rintro ⟨i, ip, is, j, js, ne, eq⟩
    exact ⟨i, mem_inter.mpr ⟨ip, mem_filter.mpr ⟨is, one_lt_card.mpr
      ⟨j, mem_filter.mpr ⟨js,eq⟩, i, mem_filter.mpr ⟨is,rfl⟩, ne⟩⟩⟩⟩

theorem double_charge (S : Finset ℕ) (g : ℕ → ℕ) :
    (colliders S g).card ≤ 2 * repeats S g := by
  let Y := colliders S g
  have sub : Y ⊆ S := filter_subset _ _
  have eq : ∑ b ∈ S.image g, (bucket Y g b).card = Y.card := by
    unfold bucket
    rw [sum_card_fiberwise_eq_card_filter,
      filter_true_of_mem (fun i hi => mem_image_of_mem g (sub hi))]
  change Y.card ≤ 2 * repeats S g
  unfold repeats
  rw [← eq, mul_sum]
  refine sum_le_sum (fun b _ => ?_)
  have le : (bucket Y g b).card ≤ (bucket S g b).card :=
    card_le_card (fun _i hi => mem_filter.mpr
      ⟨sub (mem_filter.mp hi).1, (mem_filter.mp hi).2⟩)
  by_cases ne : (bucket Y g b).Nonempty
  · obtain ⟨i, hi⟩ := ne
    obtain ⟨iy, gi⟩ := mem_filter.mp hi
    have big : 1 < (bucket S g (g i)).card := (mem_filter.mp iy).2
    rw [gi] at big
    omega
  · rw [not_nonempty_iff_eq_empty.mp ne, card_empty]
    omega

-- Deterministic implication of the bound on total repeated positions.
theorem good_map (S G : Finset ℕ) (g : ℕ → ℕ → ℕ) (s : ℕ)
    (ne : G.Nonempty)
    (budget : 2 * (∑ j ∈ G, repeats S (g j)) ≤ G.card*s) :
    ∃ j ∈ G, (colliders S (g j)).card ≤ s := by
  by_contra! many
  have lt : G.card*s < 2 * (∑ j ∈ G, repeats S (g j)) := by
    calc
      _ = ∑ _j ∈ G, s := (sum_const_nat (fun _ _ => rfl)).symm
      _ < ∑ j ∈ G, (colliders S (g j)).card := sum_lt_sum_of_nonempty ne many
      _ ≤ ∑ j ∈ G, 2 * repeats S (g j) := sum_le_sum (fun _ _ => double_charge _ _)
      _ = _ := (mul_sum _ _ _).symm
  omega

-- Rule (3). C gives singleton columns. The hypotheses allow unknown
-- coordinates between mandatory and possible supports.
def keep (J : Finset ℕ) (C : ℕ → ℕ → Finset ℕ) (R : ℕ → Finset ℕ)
    (E i : ℕ) := ∀ j ∈ J, (C j i \ R j).card ≤ E

theorem no_miss (J H : Finset ℕ) (C : ℕ → ℕ → Finset ℕ) (R : ℕ → Finset ℕ)
    (E i : ℕ) (present : i ∈ H)
    (few : ∀ j ∈ J, (H.biUnion (C j) \ R j).card ≤ E) :
    keep J C R E i := by
  intro j hj
  have sub : C j i ⊆ H.biUnion (C j) :=
    fun s hs => mem_biUnion.mpr ⟨i, present, hs⟩
  exact (card_le_card (sdiff_subset_sdiff sub Subset.rfl)).trans (few j hj)

theorem exclude (J S : Finset ℕ) (C : ℕ → ℕ → Finset ℕ) (R : ℕ → Finset ℕ)
    (E i : ℕ)
    (few : ∀ j ∈ J, (R j \ S.biUnion (C j)).card ≤ E)
    (sep : ∃ j ∈ J, 2*E < (C j i \ S.biUnion (C j)).card) :
    ¬ keep J C R E i := by
  obtain ⟨j, hj, lt⟩ := sep
  intro kept
  have sub : C j i \ S.biUnion (C j) ⊆ (C j i \ R j) ∪ (R j \ S.biUnion (C j)) := by
    intro x hx
    obtain ⟨mem, out⟩ := mem_sdiff.mp hx
    by_cases r : x ∈ R j
    · exact mem_union_right _ (mem_sdiff.mpr ⟨r,out⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨mem,r⟩)
  have bound := (card_le_card sub).trans (card_union_le _ _)
  have miss := kept j hj
  have extra := few j hj
  omega

-- Singleton labels are read exactly. False positives in Z for
-- overcrowded maps cannot hurt the final intersection.
theorem combine (S G : Finset ℕ) (g : ℕ → ℕ → ℕ) (Z : ℕ → Finset ℕ)
    (contains : ∀ j ∈ G, colliders S (g j) ⊆ Z j)
    (good : ∃ j ∈ G, Z j = colliders S (g j)) (i : ℕ) :
    (∀ j ∈ G, i ∈ (S \ colliders S (g j)) ∪ Z j) ↔ i ∈ S := by
  constructor
  · intro all
    obtain ⟨j, hj, eq⟩ := good
    have hit := all j hj
    rw [eq] at hit
    rcases mem_union.mp hit with h | h
    · exact (mem_sdiff.mp h).1
    · exact (mem_filter.mp h).1
  · intro hi j hj
    by_cases col : i ∈ colliders S (g j)
    · exact mem_union_right _ (contains j hj col)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hi,col⟩)

#print axioms pair_row
#print axioms double_charge
#print axioms good_map
#print axioms no_miss
#print axioms exclude
#print axioms combine
end PositivePairs
