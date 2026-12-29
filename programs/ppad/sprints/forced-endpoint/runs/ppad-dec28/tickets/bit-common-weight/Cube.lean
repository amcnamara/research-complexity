import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Common
open Finset
open scoped Classical

/-- Every point of S already has a partner at the next projection.
    Count the loss even when the partners are themselves in S. -/
lemma quotientLoss {A B : Type} (f : A → B) (T S : Finset A) (sub : S ⊆ T)
    (mate : ∀ x ∈ S, ∃ y ∈ T, x ≠ y ∧ f x = f y) :
    2 * (T.image f).card + S.card ≤ 2 * T.card := by
  have h (b : B) (hb : b ∈ T.image f) :
      2 + (S.filter fun a => f a = b).card ≤ 2 * (T.filter fun a => f a = b).card := by
    have weak := card_le_card (filter_subset_filter (fun a => f a = b) sub)
    by_cases e : (S.filter fun a => f a = b).Nonempty
    · obtain ⟨x,hx⟩ := e
      obtain ⟨sx,fx⟩ := mem_filter.mp hx
      obtain ⟨y,ty,ne,fy⟩ := mate x sx
      have big : 1 < (T.filter fun a => f a = b).card :=
        one_lt_card.mpr ⟨x,mem_filter.mpr ⟨sub sx,fx⟩,y,
          mem_filter.mpr ⟨ty,fy.symm.trans fx⟩,ne⟩
      omega
    · have empty := not_nonempty_iff_eq_empty.mp e
      obtain ⟨x,hx,ex⟩ := mem_image.mp hb
      have pos : 1 ≤ (T.filter fun a => f a = b).card :=
        one_le_card.mpr ⟨x,mem_filter.mpr ⟨hx,ex⟩⟩
      rw [empty, card_empty]
      omega
  have hs : S.toSet.MapsTo f (T.image f) := fun _ hx => mem_image_of_mem _ (sub hx)
  have price := sum_le_sum h
  rw [sum_add_distrib, sum_const, smul_eq_mul, Nat.mul_comm _ 2,
      ← card_eq_sum_card_fiberwise hs, ← mul_sum, ← card_eq_sum_card_image] at price
  exact price

/-- Model the already projected Boolean cube by T. The untouched
    coordinates have image S. The touched coordinates translate it by
    at most m different amounts, including 0 and v. -/
theorem cubeStep {A B : Type} [AddCommGroup A] [AddCommGroup B] (f : A →+ B)
    (T S C : Finset A) (v : A) (hv : v ≠ 0) (kill : f v = 0)
    (sub : S ⊆ T) (both : ∀ x ∈ S, x + v ∈ T)
    (cover : ∀ y ∈ T, ∃ x ∈ S, ∃ c ∈ C, x + c = y)
    (m : ℕ) (small : C.card ≤ m) :
    2 * m * (T.image f).card + T.card ≤ 2 * m * T.card := by
  have loss := quotientLoss f T S sub (fun x hx => by
    refine ⟨x+v,both x hx,?_,?_⟩
    · exact fun he => hv (add_left_cancel (show x+v = x+0 by rw [← he,add_zero]))
    · rw [map_add,kill,add_zero])
  have inc : T ⊆ (S ×ˢ C).image (fun p => p.1+p.2) := by
    intro y hy
    obtain ⟨x,hx,c,hc,eq⟩ := cover y hy
    exact mem_image.mpr ⟨(x,c),mem_product.mpr ⟨hx,hc⟩,eq⟩
  have size := (card_le_card inc).trans card_image_le
  rw [card_product] at size
  have h := size.trans (Nat.mul_le_mul_left S.card small)
  nlinarith [Nat.mul_le_mul_left m loss]

#print axioms cubeStep
end Common
