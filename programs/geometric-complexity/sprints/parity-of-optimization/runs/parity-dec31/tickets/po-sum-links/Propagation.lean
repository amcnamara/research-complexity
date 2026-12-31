import Mathlib.Topology.Connected.Basic
import Mathlib.Logic.Relation

namespace SupportPropagation
open Set
variable {I W V : Type*} [TopologicalSpace V]

/-- A chain can run through chambers other than the two being compared. -/
theorem invariant (rel : I → I → Prop) (S : I → W)
    (stable : ∀ i j, rel i j → S i = S j) {i j : I}
    (chain : Relation.ReflTransGen rel i j) : S i = S j := by
  induction chain with
  | refl => rfl
  | tail _ e ih => exact ih.trans (stable _ _ e)

/-- Even different chamber choices at the endpoints have equal support.
    Path points can lie in any number of closed chambers. -/
theorem along [Finite I] (ch : I → Set V) (closed : ∀ i, IsClosed (ch i))
    (rel : I → I → Prop) (S : I → W) (stable : ∀ i j, rel i j → S i = S j)
    (P : Set V) (conn : IsPreconnected P) (cover : ∀ v ∈ P, ∃ i, v ∈ ch i)
    (star : ∀ v ∈ P, ∀ i j, v ∈ ch i → v ∈ ch j → Relation.ReflTransGen rel i j)
    (i j : I) (hi : (P ∩ ch i).Nonempty) (hj : (P ∩ ch j).Nonempty) :
    S i = S j := by
  classical
  by_contra h
  let U := ⋃ t : {t : I // S i = S t}, ch t.1
  let Z := ⋃ t : {t : I // S i ≠ S t}, ch t.1
  have hu : IsClosed U := isClosed_iUnion_of_finite fun t => closed t.1
  have hz : IsClosed Z := isClosed_iUnion_of_finite fun t => closed t.1
  have hc : P ⊆ U ∪ Z := by
    intro v hv
    obtain ⟨t,ht⟩ := cover v hv
    by_cases he : S i = S t
    · exact .inl (mem_iUnion.mpr ⟨⟨t,he⟩,ht⟩)
    · exact .inr (mem_iUnion.mpr ⟨⟨t,he⟩,ht⟩)
  obtain ⟨x,hx,hx'⟩ := hi
  obtain ⟨y,hy,hy'⟩ := hj
  have hi' : (P ∩ U).Nonempty := ⟨x,hx,mem_iUnion.mpr ⟨⟨i,rfl⟩,hx'⟩⟩
  have hj' : (P ∩ Z).Nonempty := ⟨y,hy,mem_iUnion.mpr ⟨⟨j,h⟩,hy'⟩⟩
  obtain ⟨v,hv,hU,hZ⟩ := isPreconnected_closed_iff.mp conn U Z hu hz hc hi' hj'
  obtain ⟨s,hs⟩ := mem_iUnion.mp hU
  obtain ⟨t,ht⟩ := mem_iUnion.mp hZ
  exact t.property (s.property.trans (invariant rel S stable (star v hv s.1 t.1 hs ht)))

omit [TopologicalSpace V] in
/-- If a new link maps into a common old star, the inherited set is stable.
    No injectivity, or rank condition on the map, is used. -/
theorem transfer {J Y : Type*} (old : I → Set Y) (new : J → Set V)
    (rel : I → I → Prop) (S : I → W) (stable : ∀ i j, rel i j → S i = S j)
    (good : Set Y)
    (star : ∀ y ∈ good, ∀ i j, y ∈ old i → y ∈ old j → Relation.ReflTransGen rel i j)
    (parent : J → I) (f : V → Y) (maps : ∀ j, MapsTo f (new j) (old (parent j)))
    (j j' : J) (v : V) (hv : v ∈ new j ∩ new j') (hg : f v ∈ good) :
    S (parent j) = S (parent j') :=
  invariant rel S stable (star _ hg _ _ (maps j hv.1) (maps j' hv.2))

#print axioms invariant
#print axioms along
#print axioms transfer
end SupportPropagation
