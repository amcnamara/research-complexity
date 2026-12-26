import Std

/- G may be any predicate. Implications here are relative to a slice.
   The address map may be arbitrary and need not be independent of raw bits. -/
namespace ResidualControl

variable {X I U V : Type}
def impOn (slice g r : X → Prop) : Prop := ∀ x, slice x → g x → r x

def keep (slice g : X → Prop) (r p : I → X → Prop) (x : X) : Prop :=
  g x ∧ ∀ i, ¬impOn slice g (r i) → p i x

theorem rectangle {slice g : X → Prop} {r p : I → X → Prop} {x : X}
    (on : slice x) (h : keep slice g r p x) :
    (∀ i, impOn slice g (r i) → r i x) ∧
    (∀ i, ¬impOn slice g (r i) → p i x) :=
  ⟨fun _ hi => hi x on h.1, h.2⟩

/-- An accepting point must meet all the successor's raw requirements. -/
theorem cross {slice g : X → Prop} {r p : I → X → Prop} {x y : X}
    (on : slice x) (hx : keep slice g r p x) (hy : keep slice g r p y) :
    ∀ i, r i x ∨ p i y := by
  intro i
  by_cases hi : impOn slice g (r i)
  · exact Or.inl (hi x on hx.1)
  · exact Or.inr (hy.2 i hi)

theorem address {slice g : X → Prop} (bit : U → V → X → Bool)
    (addr : U → X → V) {x : X} (on : slice x)
    (h : keep slice g (fun i : U × V => fun z => bit i.1 i.2 z = false)
      (fun i z => addr i.1 z ≠ i.2) x) (i : U) :
    impOn slice g (fun z => bit i (addr i x) z = false) ∧
    ∀ j, impOn slice g (fun z => bit i j z = false) → bit i j x = false := by
  constructor
  · exact Classical.byContradiction fun no => h.2 (i, addr i x) no rfl
  · exact fun _ hj => hj x on h.1

theorem rawIdentifier {r p : I → X → Prop} {x y : X} {slice : X → Prop}
    (hy : ∀ i, r i y ∨ p i y)
    (agree : ∀ i, r i x ↔ r i y) :
    keep slice (fun z => ∀ i, r i x → r i z) r p y := by
  constructor
  · exact fun i h => (agree i).mp h
  · intro i no
    apply (hy i).resolve_left
    exact fun h => no (fun _ _ hraw => hraw i ((agree i).mpr h))

theorem regionalIdentifier {r p : I → X → Prop} {x y : X} {slice : X → Prop}
    (hy : ∀ i, r i y ∨ p i y)
    (agree : ∀ i, p i x ↔ p i y) :
    keep slice (fun z => ∀ i, ¬p i x → r i z) r p y := by
  constructor
  · exact fun i off => (hy i).resolve_right (fun h => off ((agree i).mpr h))
  · intro i no
    exact Classical.byContradiction fun off =>
      no (fun _ _ hraw => hraw i (fun h => off ((agree i).mp h)))

#print axioms rawIdentifier
#print axioms regionalIdentifier
#print axioms rectangle
#print axioms cross
#print axioms address
end ResidualControl
