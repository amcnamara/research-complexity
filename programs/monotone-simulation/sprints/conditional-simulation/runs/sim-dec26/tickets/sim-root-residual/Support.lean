import Std

namespace SupportCuts

variable {X Y I J : Type}
variable (lowPart : I → X → Prop) (highPart : I → J → Y → Prop)
variable (low : I → J → X → Prop) (high : I → J → Y → Prop)
variable (gate : I → J → Prop → X → Prop)
variable (highGate : I → J → Prop → Y → Prop)
variable (A : X → Prop)

/- The one bit hardwired per rectangle. The two sorts allow different
   restrictions of the same gate to the low and high words. -/
def second (i : I) (j : J) : Prop := ∃ x, A x ∧ low i j x

def edge (x : X) (y : Y) : Prop := ∃ i j, low i j x ∧ high i j y

theorem cutLow (x : X) (part : ∃ i, lowPart i x)
    (promises : ∀ i j b, lowPart i x →
      (b ∨ ¬ low i j x) → gate i j b x)
    (hx : A x) : ∃ i, ∀ j, gate i j (second low A i j) x := by
  obtain ⟨i,hi⟩ := part
  refine ⟨i, fun j => promises i j _ hi ?_⟩
  by_cases keep : low i j x
  · exact Or.inl ⟨x,hx,keep⟩
  · exact Or.inr keep

theorem cutHigh (y : Y) (part : ∀ i, ∃ j, highPart i j y)
    (promises : ∀ i j b, highPart i j y →
      highGate i j b y → b ∧ high i j y)
    (pass : ∃ i, ∀ j, highGate i j (second low A i j) y) :
    ∃ x, A x ∧ edge low high x y := by
  obtain ⟨i, all⟩ := pass
  obtain ⟨j, hj⟩ := part i
  obtain ⟨⟨x, hx, hx'⟩, hy⟩ := promises i j _ hj (all j)
  exact ⟨x,hx,i,j,hx',hy⟩

/- A single deletion off its two exceptional sets. -/
theorem deletedLow (flag guard compatible later remains : Prop)
    (ifLost : ¬ remains → flag ∧ guard)
    (ok : remains → compatible)
    (continueOn : remains → later) :
    (flag ∧ guard) ∨ (compatible ∧ later) := by
  by_cases h : remains
  · exact Or.inr ⟨ok h, continueOn h⟩
  · exact Or.inl (ifLost h)

theorem deletedHigh (flag guard compatible later remains : Prop)
    (reject : flag → ¬guard) (ok : compatible → remains)
    (passed : (flag ∧ guard) ∨ (compatible ∧ later)) :
    remains ∧ later := by
  rcases passed with ⟨f,g⟩|⟨c,l⟩
  · exact False.elim (reject f g)
  · exact ⟨ok c,l⟩

/- Any internally stable subfamily persists under sequential deletions. -/
theorem persists (seq : Nat → I → Prop) (fixed : I → Prop)
    (initial : ∀ i, fixed i → seq 0 i)
    (step : ∀ t, (∀ i, fixed i → seq t i) →
      ∀ i, fixed i → seq (t+1) i) (n : Nat) :
    ∀ i, fixed i → seq n i := by
  induction n with
  | zero => exact initial
  | succ t ih => exact step t ih

#print axioms cutLow
#print axioms cutHigh
#print axioms deletedLow
#print axioms deletedHigh
#print axioms persists
end SupportCuts
