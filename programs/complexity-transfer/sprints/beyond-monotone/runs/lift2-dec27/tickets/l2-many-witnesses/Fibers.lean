import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! For a dense set of joint inputs we only preserve the later coordinates.
The earlier ones may depend on the value being tested. -/
namespace Menu
open Finset

theorem largeFiber {X Y : Type} [DecidableEq Y] (S : Finset X) (f : X → Y)
    (hS : S.Nonempty) :
    ∃ a ∈ S.image f, S.card ≤ (S.image f).card * (S.filter fun x => f x = a).card := by
  obtain ⟨a, ha, hm⟩ := exists_max_image (S.image f)
    (fun y => (S.filter fun x => f x = y).card) (hS.image _)
  refine ⟨a, ha, ?_⟩
  calc
    S.card = ∑ y ∈ S.image f, (S.filter fun x => f x = y).card :=
      card_eq_sum_card_fiberwise (fun _ hx => mem_image_of_mem _ hx)
    _ ≤ ∑ _y ∈ S.image f, (S.filter fun x => f x = a).card := sum_le_sum hm
    _ = _ := by simp

variable {I A : Type} [LinearOrder I] [Fintype I] [DecidableEq A]

def options (S : Finset (I → A)) (x : I → A) (i : I) : Finset A :=
  (S.filter fun y => ∀ j, i < j → y j = x j).image fun y => y i

theorem member (S : Finset (I → A)) (x : I → A) (i : I) (a : A) :
    a ∈ options S x i ↔ ∃ y ∈ S, y i = a ∧ ∀ j, i < j → y j = x j := by
  simp only [options, mem_image, mem_filter]
  constructor
  · rintro ⟨y, ⟨hy, hj⟩, ha⟩
    exact ⟨y, hy, ha, hj⟩
  · rintro ⟨y, hy, ha, hj⟩
    exact ⟨y, ⟨hy, hj⟩, ha⟩

theorem branchAux (U : Finset I) (S : Finset (I → A)) (hS : S.Nonempty)
    (fixed : ∀ x ∈ S, ∀ y ∈ S, ∀ j, j ∉ U → x j = y j) :
    ∃ x ∈ S, S.card ≤ ∏ i ∈ U, (options S x i).card := by
  classical
  induction U using Finset.strongInductionOn generalizing S with
  | _ U ih =>
    rcases U.eq_empty_or_nonempty with hu|hu
    · obtain ⟨x, hx⟩ := hS
      refine ⟨x, hx, ?_⟩
      rw [hu, prod_empty, card_le_one]
      intro y hy z hz
      exact funext fun j => fixed y hy z hz j (by simp [hu])
    let i := U.max' hu
    have hi : i ∈ U := max'_mem U hu
    obtain ⟨a, ha, bound⟩ := largeFiber S (fun x => x i) hS
    let T := S.filter fun x => x i = a
    have sub : T ⊆ S := filter_subset _ _
    obtain ⟨v, hv, hva⟩ := mem_image.mp ha
    have ht : T.Nonempty := ⟨v, mem_filter.mpr ⟨hv, hva⟩⟩
    have ft : ∀ x ∈ T, ∀ y ∈ T, ∀ j, j ∉ U.erase i → x j = y j := by
      intro x hx y hy j hj
      by_cases he : j = i
      · subst j
        exact (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm
      exact fixed x (sub hx) y (sub hy) j fun h => hj (mem_erase.mpr ⟨he, h⟩)
    obtain ⟨x, hx, hh⟩ := ih (U.erase i) (erase_ssubset hi) T ht ft
    refine ⟨x, sub hx, ?_⟩
    have big : S.image (fun z => z i) ⊆ options S x i := by
      intro b hb
      obtain ⟨y, hy, e⟩ := mem_image.mp hb
      refine (member _ _ _ _).mpr ⟨y, hy, e, ?_⟩
      exact fun j h => fixed y hy x (sub hx) j fun hj => (not_le.mpr h) (le_max' U j hj)
    have mono : ∀ j ∈ U.erase i, (options T x j).card ≤ (options S x j).card := by
      intro j _
      apply card_le_card
      intro b hb
      obtain ⟨y, hy, h₁, h₂⟩ := (member _ _ _ _).mp hb
      exact (member _ _ _ _).mpr ⟨y, sub hy, h₁, h₂⟩
    rw [← mul_prod_erase _ _ hi]
    exact bound.trans (Nat.mul_le_mul (card_le_card big)
      (hh.trans (Finset.prod_le_prod' mono)))

theorem branch (S : Finset (I → A)) (hS : S.Nonempty) :
    ∃ x ∈ S, S.card ≤ ∏ i, (options S x i).card :=
  branchAux univ S hS (by simp)

#print axioms largeFiber
#print axioms member
#print axioms branch
end Menu
