import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Finset.Card

/- Identify each column with its row in a fixed template. Reach describes
   walks from S ignoring blocked vertices. The final edge back into S
   is required separately so the return has positive length. -/
namespace TemplateGuard

open Finset
open Equiv (Perm)

variable {α : Type} [DecidableEq α]

inductive Reach (Y : α → α → Prop) (S B : Finset α) : α → Prop where
  | start {a} : a ∈ S → Reach Y S B a
  | step {a b} : Reach Y S B a → Y a b → b ∉ B → Reach Y S B b

def Returns (Y : α → α → Prop) (S B : Finset α) : Prop :=
  ∃ i j, Reach Y S B i ∧ Y i j ∧ j ∈ S

def Guard (Y : α → α → Prop) (h : ℕ) : Prop :=
  ∀ S B : Finset α, Disjoint S B → S.card ≤ h → B.card < S.card → Returns Y S B

variable {Y : α → α → Prop} {h : ℕ}

/-- A shortfall between U and V is exactly that between the differences. -/
theorem shorter {U V : Finset α} (lt : V.card < U.card) :
    (V \ U).card < (U \ V).card := by
  have a := card_sdiff_add_card_inter U V
  have b := card_sdiff_add_card_inter V U
  rw [inter_comm V U] at b
  omega

theorem trapped {U V : Finset α} (hall : ∀ i ∈ U, ∀ j, Y i j → j ∈ V)
    {i : α} (hi : Reach Y (U \ V) (V \ U) i) : i ∈ U := by
  induction hi with
  | start hs => exact (mem_sdiff.mp hs).1
  | step _ edge free ih =>
    by_contra hn
    exact free (mem_sdiff.mpr ⟨hall _ ih _ edge, hn⟩)

theorem blocks {U V : Finset α} (lt : V.card < U.card)
    (hall : ∀ i ∈ U, ∀ j, Y i j → j ∈ V) (small : (U \ V).card ≤ h) :
    ¬ Guard Y h := by
  intro g
  have dis : Disjoint (U \ V) (V \ U) := by
    apply disjoint_left.mpr
    intro i hu hv
    exact (mem_sdiff.mp hu).2 (mem_sdiff.mp hv).1
  obtain ⟨i,j,hi,edge,hj⟩ := g _ _ dis small (shorter lt)
  exact (mem_sdiff.mp hj).2 (hall _ (trapped hall hi) _ edge)

/-- No appeal to the general matching theorem is needed once the Hall
    obstruction is given. -/
theorem rejects {U V : Finset α} (lt : V.card < U.card)
    (hall : ∀ i ∈ U, ∀ j, Y i j → j ∈ V)
    (few : ∀ M : Finset α, (∀ i ∈ M, ¬ Y i i) → M.card ≤ h) :
    ¬ Guard Y h := by
  apply blocks lt hall
  apply few
  intro i hi edge
  obtain ⟨hu,hv⟩ := mem_sdiff.mp hi
  exact hv (hall _ hu _ edge)

variable [Fintype α]

/-- If a permutation exists, its images on the reachable set do not
    fit in the union of the reached nonstarts and the blockers. -/
theorem accepts (π : Perm α) (inside : ∀ i, Y i (π i)) : Guard Y h := by
  classical
  intro S B _ _ size
  by_contra no
  let R := univ.filter (Reach Y S B)
  have sub : S ⊆ R := by
    intro i hi
    exact mem_filter.mpr ⟨mem_univ _, Reach.start hi⟩
  have images : R.image π ⊆ (R \ S) ∪ B := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hj
    have path := (mem_filter.mp hi).2
    by_cases hb : π i ∈ B
    · exact mem_union_right _ hb
    have hs : π i ∉ S := fun e => no ⟨i, π i, path, inside i, e⟩
    exact mem_union_left _ (mem_sdiff.mpr
      ⟨mem_filter.mpr ⟨mem_univ _, .step path (inside i) hb⟩, hs⟩)
  have bound := (card_le_card images).trans (card_union_le _ _)
  rw [card_image_of_injective _ π.injective] at bound
  have := card_sdiff_add_card_inter R S
  rw [inter_eq_right.mpr sub] at this
  omega

#print axioms accepts
#print axioms rejects

end TemplateGuard
