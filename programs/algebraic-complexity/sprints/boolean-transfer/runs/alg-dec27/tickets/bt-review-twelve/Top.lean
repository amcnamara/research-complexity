import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card

/- A support in F represents one monomial with coefficient one.
   T chooses a half in each block. In each first half, a marks the
   coordinate to remove and b marks one that stays. -/
namespace TopPair
open Finset
variable {ι X : Type*} [DecidableEq X]

structure Layer (ι X : Type*) [DecidableEq X] (F : Finset (Finset X))
    (I : Finset X) (d : ℕ) where
  T : (ι → Bool) → Finset X
  a : ι → X
  b : ι → X
  top : ∀ u ∈ F, u.card < d ∨ ∃ e, u = T e
  present : ∀ e, T e ∈ F
  size : ∀ e, (T e).card = d
  left : ∀ e i, a i ∈ T e ↔ e i = true
  mate : ∀ e i, b i ∈ T e ↔ e i = true
  chosen : ∀ i, a i ∈ I
  stays : ∀ i, b i ∉ I
  inside : I ⊆ T (fun _ => true)
  apart : Disjoint (T (fun _ => false)) (T (fun _ => true) \ I)

variable {F : Finset (Finset X)} {I : Finset X} {m n : ℕ}

theorem unique (h : Layer ι X F I (2*m+n)) (hi : I.card = 2*n) :
    ((F ×ˢ F).filter fun p =>
      I ⊆ p.2 ∧ 4*m ≤ (p.1 ∪ (p.2 \ I)).card) =
      {(h.T (fun _ => false), h.T (fun _ => true))} := by
  ext ⟨u,v⟩
  simp only [mem_filter, mem_product, mem_singleton, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨hu,hv⟩,hiv,hdeg⟩
    have hb : ∀ w ∈ F, w.card ≤ 2*m+n := by
      intro w hw
      rcases h.top w hw with lt | ⟨e,rfl⟩
      · exact lt.le
      · exact (h.size e).le
    have h1 := hb u hu
    have h2 := hb v hv
    have h3 := card_le_card hiv
    have h4 := card_sdiff hiv
    have h5 := card_union_le u (v \ I)
    have dis : Disjoint u (v \ I) := card_union_eq_card_add_card.mp (by omega)
    obtain ⟨e,rfl⟩ := (h.top u hu).resolve_left (by omega)
    obtain ⟨f,rfl⟩ := (h.top v hv).resolve_left (by omega)
    have all : f = fun _ => true :=
      funext fun i => (h.left f i).mp (hiv (h.chosen i))
    have none : e = fun _ => false := by
      funext i
      have hmate := (h.mate f i).mpr (congrFun all i)
      have hm : h.b i ∈ h.T f \ I := mem_sdiff.mpr ⟨hmate,h.stays i⟩
      cases hval : e i with
      | false => rfl
      | true => exact (disjoint_left.mp dis ((h.mate e i).mpr hval) hm).elim
    exact ⟨congrArg h.T none, congrArg h.T all⟩
  · rintro ⟨rfl,rfl⟩
    refine ⟨⟨h.present _, h.present _⟩,h.inside,?_⟩
    rw [card_union_of_disjoint h.apart, card_sdiff h.inside, h.size, h.size, hi]
    omega

#print axioms TopPair.unique
end TopPair
