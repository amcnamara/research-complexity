import Mathlib.Data.Finset.Card

namespace RenewalKeys
open Finset

variable {I J X R K V : Type*} {must : Prop}

/-- Majority as in ScalarQueries.Channel. An old map and a new map
    will belong to separate pools. -/
def vote (pool : Finset I) (p : I → Prop) :=
  ∃ s : Finset I, s ⊆ pool ∧ pool.card < 2*s.card ∧ ∀ i ∈ s, p i

theorem protects {pool : Finset I} {a b : I → Prop} (ha : vote pool a)
    (hb : vote pool b) : ∃ i, a i ∧ b i := by
  classical
  obtain ⟨s,hs,hcs,sa⟩ := ha
  obtain ⟨t,ht,hct,tb⟩ := hb
  have h := card_union_add_card_inter s t
  have cap := card_le_card (union_subset hs ht)
  obtain ⟨i,hi⟩ := card_pos.mp (show 0 < (s ∩ t).card by omega)
  exact ⟨i, sa i (mem_inter.mp hi).1, tb i (mem_inter.mp hi).2⟩

def accurate (needed : Prop) (ideal got : R → Prop) :=
  (∀ y, got y → ideal y) ∧ (needed → ∀ y, ideal y → got y)

def imageOf (F : X → Prop) (map : X → R) (y : R) :=
  ∃ x, F x ∧ map x = y

/-- Complete row observations can live in a smaller space than the true
    domain. Compute a joint value from a single complete observation. -/
theorem project {F : X → Prop} {observed : X → R} {stored : R → Prop}
    (h : accurate must (imageOf F observed) stored) (out : R → K) :
    accurate must (imageOf F (out ∘ observed)) (imageOf stored out) := by
  constructor
  · rintro k ⟨r, hr, rfl⟩
    obtain ⟨x,hx,rfl⟩ := h.1 r hr
    exact ⟨x,hx,rfl⟩
  · rintro req k ⟨x,hx,rfl⟩
    exact ⟨observed x,h.2 req _ ⟨x,hx,rfl⟩,rfl⟩

/-- The new key can collide. Only the projected image is asserted. -/
theorem reindex {pool : Finset I} {F : X → Prop} {observed : X → R}
    {bank : I → R → Prop}
    (h : vote pool fun i => accurate must (imageOf F observed) (bank i))
    (out : R → K × V) :
    accurate must (imageOf F (out ∘ observed))
      (fun kv => vote pool fun i => imageOf (bank i) out kv) := by
  constructor
  · intro kv bit
    obtain ⟨_,hi,flag⟩ := protects h bit
    exact (project hi out).1 kv flag
  · intro req kv ideal
    obtain ⟨s,hs,m,hi⟩ := h
    exact ⟨s,hs,m,fun i v => (project (hi i v) out).2 req kv ideal⟩

/-- After projected sums in the other representation, a known member at
    auxiliary zero suffices. No demand for nonempty rows at false states. -/
theorem lookup {pool : Finset J} {F : X → Prop} {key : J → X → K}
    {val : X → V} {arrive : J → K × V → Prop}
    {x : X} (member : F x) {enabled : Prop} (guard : must → enabled)
    (good : vote pool fun j =>
      (∀ y, F y → key j y = key j x → y = x) ∧
      accurate must (imageOf F (fun y => (key j y, val y))) (arrive j)) :
    accurate must (fun v => val x = v)
      (fun v => enabled ∧ vote pool fun j => arrive j (key j x, v)) := by
  constructor
  · intro v bit
    obtain ⟨j,⟨inj,h⟩,flag⟩ := protects good bit.2
    obtain ⟨y,hy,eq⟩ := h.1 _ flag
    have m := Prod.mk.inj eq
    exact (congrArg val (inj y hy m.1)).symm.trans m.2
  · rintro req v rfl
    obtain ⟨s,hs,m,hi⟩ := good
    exact ⟨guard req,s,hs,m,fun i h => (hi i h).2.2 req _ ⟨x,member,rfl⟩⟩

#print axioms protects
#print axioms project
#print axioms reindex
#print axioms lookup
end RenewalKeys
