/- The inputs to a fixed meeting gate may be signed wires.
The first argument is shown first. Its actual polarity is arbitrary. -/
namespace SwitchedCorner

def tab (a b c d x y : Bool) : Bool :=
  if x then (if y then d else c) else (if y then b else a)

/-- At switch zero the selected corner is 11. At one it is 00.
The ties and inequalities needed at the meeting gate force both
incoming zero values to change. No assumption on the 01 case at
switch zero or on the 11 case at switch one is necessary. -/
theorem flips : ∀ a b c d p q r s : Bool,
    let f := tab a b c d
    f p q = f (!p) q →
    f (!p) (!q) ≠ f (!p) q →
    f r s ≠ f (!r) s →
    f r s ≠ f r (!s) →
    r ≠ p ∧ s ≠ q := by
  intro a b c d
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- A sole operand beyond the switch bit cannot vary if it factors
through a constant or through a bit distinguishing the diagonal. -/
theorem clamp (z : Bool → Bool → Bool) (h : Bool → Bool)
    (shape : (∀ i j, z i j = z false false) ∨ z false false ≠ z true true)
    (lo : h (z false false) = true) (hi : h (z true true) = true) :
    ∀ i j, h (z i j) = true := by
  intro i j
  rcases shape with fixed | diff
  · rw [fixed i j, lo]
  · have two : ∀ a b c : Bool, a ≠ b → c = a ∨ c = b := by decide
    rcases two _ _ (z i j) diff with h0 | h1
    · rw [h0, lo]
    · rw [h1, hi]

/-- If the earlier private branch is constant in the first context,
the later entry must be exactly i AND j there. In the second context
the later entry must pass j when i is zero. -/
theorem collapse : ∀ p q h0 h1 k0 : Bool,
    let out := fun y => if y then q else p
    out false = false → out h0 = false → out h1 = true →
    k0 ≠ false → h0 = false ∧ h1 = true ∧ k0 ≠ h0 := by decide

#print axioms collapse
#print axioms flips
#print axioms clamp
end SwitchedCorner
