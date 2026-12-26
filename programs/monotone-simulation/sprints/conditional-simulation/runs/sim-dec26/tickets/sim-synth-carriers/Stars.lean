import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max

namespace Carriers
open Finset
variable {C B E : Type} [DecidableEq E]

/-- Each leaf can have a unique missing edge at only one center. -/
theorem cheapRow [DecidableEq B] (s : Finset C) (ne : s.Nonempty) (u : Finset B)
    (T : C → Finset B) (sub : ∀ c ∈ s, T c ⊆ u)
    (only : ∀ c ∈ s, ∀ d ∈ s, ∀ b, b ∈ T c → b ∈ T d → c = d) :
    ∃ c ∈ s, s.card * (T c).card ≤ u.card := by
  obtain ⟨c, hc, hmin⟩ := s.exists_min_image (fun i => (T i).card) ne
  refine ⟨c, hc, ?_⟩
  have disj : (s : Set C).PairwiseDisjoint T := by
    intro i hi j hj hne
    exact disjoint_left.mpr fun b h₁ h₂ => hne (only i hi j hj b h₁ h₂)
  calc
    _ = ∑ _i ∈ s, (T c).card := by simp
    _ ≤ ∑ i ∈ s, (T i).card := sum_le_sum hmin
    _ = (s.biUnion T).card := (card_biUnion disj).symm
    _ ≤ u.card := card_le_card (biUnion_subset.mpr sub)

/-- In a star forest, any row of degree at least two has only
    degree-one neighbors. Deleting all its retained edges therefore
    activates their individual requests on a proof of the second branch. -/
theorem forcedRow (s : Finset C) (R : C → Finset B) (x z : C → B → Prop)
    (c : C) (hc : c ∈ s) (big : 2 ≤ (R c).card)
    (star : ∀ i ∈ s, 2 ≤ (R i).card → ∀ b ∈ R i, ∀ j ∈ s, j ≠ i → b ∉ R j)
    (absent : ∀ i ∈ s, ∀ b ∈ R i, ¬ x i b)
    (req : ∀ b ∈ R c, x c b ∨ z c b ∨ ∃ j ∈ s, j ≠ c ∧ b ∈ R j) :
    ∀ b ∈ R c, z c b := by
  intro b hb
  rcases req b hb with hx | hz | ⟨j,hj,hne,hm⟩
  · exact False.elim (absent c hc b hb hx)
  · exact hz
  · exact False.elim (star c hc big b hb j hj hne hm)

/-- A conjunction of old raw bits accepting two distinct minimum
    positives also accepts their common subword. The separator premise
    supplies a forbidden extension of every such common subword. -/
theorem onePerCopy (Y : Finset (Finset E)) (no : Finset E → Prop)
    (sep : ∀ u ∈ Y, ∀ v ∈ Y, u ≠ v → ∃ z, u ∩ v ⊆ z ∧ no z)
    (S : Finset E) (safe : ∀ z, no z → ¬ S ⊆ z)
    (u : Finset E) (hu : u ∈ Y) (su : S ⊆ u)
    (v : Finset E) (hv : v ∈ Y) (sv : S ⊆ v) :
    u = v := by
  by_contra h
  obtain ⟨z,hz,hn⟩ := sep u hu v hv h
  exact safe z hn (Subset.trans (subset_inter su sv) hz)

#print axioms cheapRow
#print axioms forcedRow
#print axioms onePerCopy
end Carriers
