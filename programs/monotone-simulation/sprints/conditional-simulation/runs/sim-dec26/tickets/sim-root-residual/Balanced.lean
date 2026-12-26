import Std

namespace BalancedTerminal

/- A relation between indexed positive and negative pieces of an
   exact projection problem. The predicates 'inside' refer to the
   tested negative, before and after mapping, respectively. -/
theorem refinement {I J : Type}
    (small large : I → J → Prop) (inside inside' : J → Prop)
    (same : ∀ j, inside' j → inside j)
    (preserved : ∀ i j, small i j → large i j)
    (witness : ∃ i, ∀ j, inside j → small i j) :
    ∃ i, ∀ j, inside' j → large i j := by
  obtain ⟨i, hi⟩ := witness
  exact ⟨i, fun j hj => preserved i j (hi j (same j hj))⟩

variable {I Z : Type}

def compatible (offer ok : I → Z → Prop)
    (pair : I → Z → I → Z → Prop) : Prop :=
  ∃ keep : I → Z → Prop,
    (∀ i, ∃ z, keep i z) ∧
    (∀ i z, keep i z → offer i z ∧ ok i z) ∧
    (∀ i z, keep i z → ∀ j, ∃ w, keep j w ∧ pair i z j w)

theorem transfer (offer ok ok' : I → Z → Prop)
    (pair pair' : I → Z → I → Z → Prop)
    (liftOne : ∀ i z, ok i z → ok' i z)
    (liftTwo : ∀ i z j w, pair i z j w → pair' i z j w)
    (live : compatible offer ok pair) : compatible offer ok' pair' := by
  obtain ⟨keep, full, allOne, allTwo⟩ := live
  refine ⟨keep, full, ?_, ?_⟩
  · intro i z hz
    have h := allOne i z hz
    exact ⟨h.1, liftOne i z h.2⟩
  · intro i z hz j
    obtain ⟨w, hw, p⟩ := allTwo i z hz j
    exact ⟨w, hw, liftTwo i z j w p⟩

theorem distributed (offer ok : I → Z → Prop)
    (pair : I → Z → I → Z → Prop) (damaged : I → Prop)
    (loss : ∃ j, damaged j)
    (excluded : ∀ j, damaged j → ∀ z, offer j z → ¬ok j z) :
    ¬compatible offer ok pair := by
  rintro ⟨_, full, every, _⟩
  obtain ⟨j, hj⟩ := loss
  obtain ⟨z, hz⟩ := full j
  have h := every j z hz
  exact excluded j hj z h.1 h.2

theorem commonSlots (s touched hits : Nat)
    (room : 2 * touched ≤ s) (half : hits ≤ s/2) :
    hits ≤ s - touched := by omega

theorem stock (l p r g w capacity : Nat) (fits : p + w + r ≤ capacity)
    (positive : l+w < p) (span : g ≤ r) :
    2*w+(r-g)+(p-l-w) ≤ capacity := by omega

theorem weights (a b code r g : Nat) (extra : a < b) (_ok : g ≤ r) :
    a+code < b+code+(r-g) ∧ a < b := by omega

#print axioms refinement
#print axioms transfer
#print axioms distributed
#print axioms commonSlots
#print axioms stock
#print axioms weights
end BalancedTerminal
