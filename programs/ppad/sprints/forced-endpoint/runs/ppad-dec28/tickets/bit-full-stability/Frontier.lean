import Mathlib.Data.Finset.Basic

namespace GateFrontier
open Finset

variable {V : Type} [DecidableEq V] (earlier : V → V → Prop)
  [DecidableRel earlier]

/-- All strict ancestors, independent of which ready gates we flip. -/
def past (gates front : Finset V) : Finset V :=
  gates.filter (fun v => ∃ u ∈ front, earlier v u)

def ideal (gates frozen : Finset V) : Prop :=
  frozen ⊆ gates ∧ ∀ v ∈ frozen, ∀ u ∈ gates, earlier u v → u ∈ frozen

theorem independent (trans : ∀ a b c, earlier a b → earlier b c → earlier a c)
    (gates front pick : Finset V) (sub : front ⊆ gates)
    (anti : ∀ a ∈ front, ∀ b ∈ front, ¬earlier a b) (inFront : pick ⊆ front) :
    ideal earlier gates (past earlier gates front ∪ pick) ∧
    (past earlier gates front ∪ pick) ∩ front = pick := by
  constructor
  · constructor
    · exact union_subset (filter_subset _ _) (inFront.trans sub)
    intro v hv u hu huv
    refine mem_union_left _ (mem_filter.mpr ⟨hu, ?_⟩)
    rcases mem_union.mp hv with hp | hc
    · obtain ⟨_, z, hz, hvz⟩ := mem_filter.mp hp
      exact ⟨z, hz, trans u v z huv hvz⟩
    · exact ⟨v, inFront hc, huv⟩
  · ext x
    simp only [mem_inter, mem_union]
    constructor
    · rintro ⟨hp | hc, hx⟩
      · obtain ⟨_, z, hz, he⟩ := mem_filter.mp hp
        exact False.elim (anti x hx z hz he)
      · exact hc
    · exact fun h => ⟨Or.inr h, inFront h⟩

/-- On one common row, some legal prefix realizes any proposed values.
The consumer depends only on the restriction of its input to front. -/
theorem arbitrary (trans : ∀ a b c, earlier a b → earlier b c → earlier a c)
    (gates front : Finset V) (sub : front ⊆ gates)
    (anti : ∀ a ∈ front, ∀ b ∈ front, ¬earlier a b)
    (ordinary want : V → Bool) (suffix : (V → Bool) → Bool) (label : Bool)
    (locality : ∀ u v, (∀ a ∈ front, u a = v a) → suffix u = suffix v)
    (stable : ∀ pick : Finset V, pick ⊆ front →
       ideal earlier gates (past earlier gates front ∪ pick) →
       suffix (fun a => if a ∈ pick then !(ordinary a) else ordinary a) = label) :
    suffix want = label := by
  let pick := front.filter (fun a => want a ≠ ordinary a)
  have hp : pick ⊆ front := filter_subset _ _
  have ok := independent earlier trans gates front pick sub anti hp
  refine Eq.trans ?_ (stable pick hp ok.1)
  apply locality
  intro a ha
  simp only [pick, mem_filter, ha, true_and]
  cases want a <;> cases ordinary a <;> decide

#print axioms independent
#print axioms arbitrary
end GateFrontier
