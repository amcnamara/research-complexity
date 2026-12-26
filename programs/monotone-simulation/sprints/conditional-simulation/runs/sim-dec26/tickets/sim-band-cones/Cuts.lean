import Std

namespace EndCuts

/-- Intersection of no-covering outer tests. Costed separately as binary AND. -/
theorem upper (f : Prop) (tests : I → Prop)
    (valid : ∀ i, f → tests i) (cover : ¬f → ∃ i, ¬tests i) :
    (∀ i, tests i) ↔ f := by
  constructor
  · intro h
    apply Classical.byContradiction
    intro hbad
    obtain ⟨i, hi⟩ := cover hbad
    exact hi (h i)
  · exact fun h i => valid i h

theorem lower (f : Prop) (tests : I → Prop)
    (valid : ∀ i, tests i → f) (cover : f → ∃ i, tests i) :
    (∃ i, tests i) ↔ f := by
  constructor
  · rintro ⟨i, hi⟩
    exact valid i hi
  · exact cover

def score (i f : Nat) := 2*(i+1+(1-f))+f

theorem reverseBit (i f : Nat) (bit : f ≤ 1) :
    score i f = 2*i+4-f := by unfold score; omega

theorem odd (i j f : Nat) (bit : f ≤ 1) :
    (2*j+3 ≤ score i f ↔ j ≤ i) := by rw [reverseBit i f bit]; omega

theorem even (i j f : Nat) (bit : f ≤ 1) :
    (2*j+4 ≤ score i f ↔ j < i ∨ (j = i ∧ f = 0)) := by
  rw [reverseBit i f bit]
  omega

theorem defeats (i j cy cz d : Nat) (cap raiseOnly : Bool)
    (le : i ≤ j) (last : j < d) :
    let y := if cap then min (i+1) cy else i+1
    let z := if raiseOnly then max (j+2) cz else j+2
    y < d+2 ∧ 0 < z ∧ 2*y+1 < 2*z := by
  cases cap <;> cases raiseOnly <;> simp <;> omega

theorem centers (i d f c : Nat) (last : i < d) (one : f ≤ 1) :
    0 < max (i+1+(1-f)) c ∧ min (i+1+(1-f)) c < d+2 := by omega

theorem cross (B b u left right : Nat)
    (orders : b+1 < u) (sizes : left ≤ B+1 ∧ right ≤ B+1) (room : b ≤ B) :
    max left right < B-b+u := by omega

#print axioms upper
#print axioms lower
#print axioms reverseBit
#print axioms odd
#print axioms even
#print axioms defeats
#print axioms centers
#print axioms cross
end EndCuts
