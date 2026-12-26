import Std

/- Arbitrary G and implications on the entire slice. A simultaneous
   choice of sides is equivalent to the pairwise cross condition.
   Every chosen side assignment gives a permitted subcollection. -/
namespace ResidualCompatibility

variable {X I : Type}

def cover (slice g : X → Prop) (r p : I → X → Prop) (x : X) : Prop :=
  g x ∧ ∀ i, ¬(∀ y, slice y → g y → r i y) → p i x

def hit (r p : I → X → Prop) (a : I → Prop) (x : X) : Prop :=
  (∀ i, a i → r i x) ∧ (∀ i, ¬a i → p i x)

def compatible (r p : I → X → Prop) (s : X → Prop) : Prop :=
  ∀ x y, s x → s y → ∀ i, r i x ∨ p i y

theorem orient (r p : I → X → Prop) (s : X → Prop) :
    compatible r p s ↔ ∃ a : I → Prop, ∀ x, s x → hit r p a x := by
  constructor
  · intro ok
    refine ⟨fun i => ∀ y, s y → r i y, ?_⟩
    intro x hx
    refine ⟨fun _ all => all x hx, ?_⟩
    intro i no
    exact Classical.byContradiction fun off =>
      no (fun y hy => (ok y x hy hx i).resolve_right off)
  · rintro ⟨a, ok⟩ x y hx hy i
    by_cases hi : a i
    · exact Or.inl ((ok x hx).1 i hi)
    · exact Or.inr ((ok y hy).2 i hi)

theorem hitToCover (slice : X → Prop) (r p : I → X → Prop) (a : I → Prop)
    {x : X} (h : hit r p a x) :
    cover slice (fun y => ∀ i, a i → r i y) r p x :=
  ⟨h.1, fun i no => h.2 i (fun hi => no (fun _ _ g => g i hi))⟩

theorem singleIdentifier (slice : X → Prop) (r p : I → X → Prop)
    (s : X → Prop) (onSlice : ∀ x, s x → slice x) :
    (∃ g : X → Prop, ∀ x, s x → cover slice g r p x) ↔
    (∃ a : I → Prop, ∀ x, s x → cover slice (fun y => ∀ i, a i → r i y) r p x) := by
  constructor
  · rintro ⟨g, ok⟩
    let a := fun i => ∀ y, slice y → g y → r i y
    refine ⟨a, fun x hx => hitToCover slice r p a ?_⟩
    exact ⟨fun _ hi => hi x (onSlice x hx) (ok x hx).1, (ok x hx).2⟩
  · rintro ⟨a, ok⟩
    exact ⟨fun y => ∀ i, a i → r i y, ok⟩

theorem coveredIffCompatible (slice : X → Prop) (r p : I → X → Prop)
    (s : X → Prop) (onSlice : ∀ x, s x → slice x) :
    (∃ g : X → Prop, ∀ x, s x → cover slice g r p x) ↔ compatible r p s := by
  constructor
  · rintro ⟨g, ok⟩ x y hx hy i
    by_cases hi : ∀ z, slice z → g z → r i z
    · exact Or.inl (hi x (onSlice x hx) (ok x hx).1)
    · exact Or.inr ((ok y hy).2 i hi)
  · intro ok
    obtain ⟨a, ha⟩ := (orient r p s).mp ok
    exact ⟨fun y => ∀ i, a i → r i y, fun x hx => hitToCover slice r p a (ha x hx)⟩

#print axioms orient
#print axioms hitToCover
#print axioms singleIdentifier
#print axioms coveredIffCompatible
end ResidualCompatibility
